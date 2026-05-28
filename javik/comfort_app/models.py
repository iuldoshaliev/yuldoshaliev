from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class ProductType(db.Model):

    __tablename__ = 'product_type'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    coefficient = db.Column(db.Float, nullable=False)

    products = db.relationship('Product', back_populates='product_type')

    def __repr__(self):
        return f"<ProductType {self.name}>"

class MaterialType(db.Model):

    __tablename__ = 'material_type'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False, unique=True)
    loss_percentage = db.Column(db.Float, nullable=False)

    products = db.relationship('Product', back_populates='main_material')

    def __repr__(self):
        return f"<MaterialType {self.name}>"

class Workshop(db.Model):

    __tablename__ = 'workshop'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    workshop_type = db.Column(db.String(100), nullable=False)
    worker_count = db.Column(db.Integer, nullable=False)

    product_links = db.relationship('ProductWorkshop', back_populates='workshop')

    def __repr__(self):
        return f"<Workshop {self.name}>"

class Product(db.Model):

    __tablename__ = 'product'

    id = db.Column(db.Integer, primary_key=True)
    article = db.Column(db.Integer, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    product_type_id = db.Column(db.Integer, db.ForeignKey('product_type.id'), nullable=False)
    min_cost = db.Column(db.Numeric(10, 2), nullable=False)
    main_material_id = db.Column(db.Integer, db.ForeignKey('material_type.id'), nullable=False)

    product_type = db.relationship('ProductType', back_populates='products')
    main_material = db.relationship('MaterialType', back_populates='products')
    workshop_links = db.relationship('ProductWorkshop', back_populates='product',
                                     cascade='all, delete-orphan')

    @property
    def total_production_time(self):

        return sum(link.production_time for link in self.workshop_links)

    def __repr__(self):
        return f"<Product {self.name}>"

class ProductWorkshop(db.Model):

    __tablename__ = 'product_workshop'

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    workshop_id = db.Column(db.Integer, db.ForeignKey('workshop.id'), nullable=False)
    production_time = db.Column(db.Float, nullable=False)

    product = db.relationship('Product', back_populates='workshop_links')
    workshop = db.relationship('Workshop', back_populates='product_links')

    def __repr__(self):
        return f"<ProductWorkshop product={self.product_id} workshop={self.workshop_id}>"

class User(db.Model):

    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(50), nullable=False)
    full_name = db.Column(db.String(200), nullable=False)
    login = db.Column(db.String(150), nullable=False, unique=True)
    password = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"<User {self.full_name}>"
