from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import db, ProductType, MaterialType, Workshop, Product, ProductWorkshop, User
from import_data import import_all_data

app = Flask(__name__)
app.config['SECRET_KEY'] = 'comfort-secret-key-2025'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///comfort.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():

    search_query = request.args.get('search', '').strip()
    sort_order = request.args.get('sort', '')
    filter_type = request.args.get('type', '')

    query = Product.query.join(ProductType).join(MaterialType)

    if search_query:
        query = query.filter(
            db.or_(
                Product.name.ilike(f'%{search_query}%'),
                Product.article.cast(db.String).ilike(f'%{search_query}%'),
                ProductType.name.ilike(f'%{search_query}%'),
                MaterialType.name.ilike(f'%{search_query}%')
            )
        )

    if filter_type:
        query = query.filter(ProductType.name == filter_type)

    if sort_order == 'asc':
        query = query.order_by(Product.min_cost.asc())
    elif sort_order == 'desc':
        query = query.order_by(Product.min_cost.desc())

    products = query.all()
    product_types = ProductType.query.all()

    for p in products:
        p._total_time = round(p.total_production_time, 1)

    return render_template('index.html',
                           products=products,
                           product_types=product_types,
                           search_query=search_query,
                           sort_order=sort_order,
                           filter_type=filter_type)

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        login_input = request.form.get('login', '').strip()
        password_input = request.form.get('password', '').strip()

        user = User.query.filter_by(login=login_input).first()
        if user and user.password == password_input:
            session['user_id'] = user.id
            session['user_name'] = user.full_name
            session['user_role'] = user.role
            flash(f'Добро пожаловать, {user.full_name}!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Неверный логин или пароль', 'danger')

    return render_template('login.html')

@app.route('/logout')
def logout():

    session.clear()
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('index'))

@app.route('/product/add', methods=['GET', 'POST'])
def add_product():

    if 'user_id' not in session:
        flash('Для добавления продукции необходимо авторизоваться', 'warning')
        return redirect(url_for('login'))

    if request.method == 'POST':
        try:
            article = int(request.form.get('article'))
            name = request.form.get('name', '').strip()
            product_type_id = int(request.form.get('product_type_id'))
            min_cost = float(request.form.get('min_cost'))
            main_material_id = int(request.form.get('main_material_id'))

            if min_cost < 0:
                flash('Стоимость не может быть отрицательной', 'danger')
                return redirect(url_for('add_product'))

            product = Product(
                article=article,
                name=name,
                product_type_id=product_type_id,
                min_cost=min_cost,
                main_material_id=main_material_id
            )
            db.session.add(product)
            db.session.commit()
            flash('Продукция успешно добавлена', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Ошибка при добавлении: {str(e)}', 'danger')

    product_types = ProductType.query.all()
    materials = MaterialType.query.all()
    return render_template('product_form.html',
                           product=None,
                           product_types=product_types,
                           materials=materials)

@app.route('/product/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):

    if 'user_id' not in session:
        flash('Для редактирования необходимо авторизоваться', 'warning')
        return redirect(url_for('login'))

    product = Product.query.get_or_404(product_id)

    if request.method == 'POST':
        try:
            product.article = int(request.form.get('article'))
            product.name = request.form.get('name', '').strip()
            product.product_type_id = int(request.form.get('product_type_id'))
            product.min_cost = float(request.form.get('min_cost'))
            product.main_material_id = int(request.form.get('main_material_id'))

            if product.min_cost < 0:
                flash('Стоимость не может быть отрицательной', 'danger')
                return redirect(url_for('edit_product', product_id=product_id))

            db.session.commit()
            flash('Продукция успешно обновлена', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Ошибка при обновлении: {str(e)}', 'danger')

    product_types = ProductType.query.all()
    materials = MaterialType.query.all()
    return render_template('product_form.html',
                           product=product,
                           product_types=product_types,
                           materials=materials)

@app.route('/product/delete/<int:product_id>', methods=['POST'])
def delete_product(product_id):

    if 'user_id' not in session:
        flash('Для удаления необходимо авторизоваться', 'warning')
        return redirect(url_for('login'))

    product = Product.query.get_or_404(product_id)
    try:
        db.session.delete(product)
        db.session.commit()
        flash('Продукция удалена', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Ошибка при удалении: {str(e)}', 'danger')

    return redirect(url_for('index'))

@app.route('/workshops')
def workshops():

    workshops_list = Workshop.query.all()
    return render_template('workshops.html', workshops=workshops_list)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if not ProductType.query.first():
            import_all_data(app)
    app.run(debug=True, port=5000)
