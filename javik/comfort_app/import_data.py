import pandas as pd
import os
from models import db, ProductType, MaterialType, Workshop, Product, ProductWorkshop, User

def import_all_data(app):

    data_dir = os.path.join(os.path.dirname(__file__), 'data')

    with app.app_context():
        db.session.query(ProductWorkshop).delete()
        db.session.query(Product).delete()
        db.session.query(Workshop).delete()
        db.session.query(MaterialType).delete()
        db.session.query(ProductType).delete()
        db.session.query(User).delete()
        db.session.commit()

        df_pt = pd.read_excel(os.path.join(data_dir, 'Product_type_import.xlsx'))
        pt_map = {}
        for _, row in df_pt.iterrows():
            pt = ProductType(
                name=row['Тип продукции'],
                coefficient=float(row['Коэффициент типа продукции'])
            )
            db.session.add(pt)
            db.session.flush()
            pt_map[pt.name] = pt.id

        df_mt = pd.read_excel(os.path.join(data_dir, 'Material_type_import.xlsx'))
        mt_map = {}
        for _, row in df_mt.iterrows():
            mt = MaterialType(
                name=row['Тип материала'],
                loss_percentage=float(row['Процент потерь сырья'])
            )
            db.session.add(mt)
            db.session.flush()
            mt_map[mt.name] = mt.id

        df_ws = pd.read_excel(os.path.join(data_dir, 'Workshops_import.xlsx'))
        ws_map = {}
        for _, row in df_ws.iterrows():
            ws = Workshop(
                name=row['Название цеха'],
                workshop_type=row['Тип цеха'],
                worker_count=int(row['Количество человек для производства '])
            )
            db.session.add(ws)
            db.session.flush()
            ws_map[ws.name] = ws.id

        df_pr = pd.read_excel(os.path.join(data_dir, 'Products_import.xlsx'))
        product_map = {}
        for _, row in df_pr.iterrows():
            pr = Product(
                article=int(row['Артикул']),
                name=row['Наименование продукции'],
                product_type_id=pt_map.get(row['Тип продукции']),
                min_cost=float(row['Минимальная стоимость для партнера']),
                main_material_id=mt_map.get(row['Основной материал'])
            )
            db.session.add(pr)
            db.session.flush()
            product_map[pr.name] = pr.id

        df_pw = pd.read_excel(os.path.join(data_dir, 'Product_workshops_import.xlsx'))
        for _, row in df_pw.iterrows():
            pw = ProductWorkshop(
                product_id=product_map.get(row['Наименование продукции']),
                workshop_id=ws_map.get(row['Название цеха']),
                production_time=float(row['Время изготовления, ч'])
            )
            db.session.add(pw)

        df_us = pd.read_excel(os.path.join(data_dir, 'user_import.xlsx'))
        for _, row in df_us.iterrows():
            if pd.isna(row['Роль сотрудника']):
                continue
            user = User(
                role=row['Роль сотрудника'],
                full_name=row['ФИО'],
                login=row['Логин'],
                password=str(row['Пароль'])
            )
            db.session.add(user)

        db.session.commit()
        print("Импорт данных завершён успешно!")

if __name__ == '__main__':
    from app import app
    import_all_data(app)
