BEGIN TRANSACTION;

CREATE TABLE material_type (
	id INTEGER NOT NULL, 
	name VARCHAR(150) NOT NULL, 
	loss_percentage FLOAT NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
);

CREATE TABLE product (
	id INTEGER NOT NULL, 
	article INTEGER NOT NULL, 
	name VARCHAR(200) NOT NULL, 
	product_type_id INTEGER NOT NULL, 
	min_cost NUMERIC(10, 2) NOT NULL, 
	main_material_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(product_type_id) REFERENCES product_type (id), 
	FOREIGN KEY(main_material_id) REFERENCES material_type (id)
);

CREATE TABLE product_type (
	id INTEGER NOT NULL, 
	name VARCHAR(100) NOT NULL, 
	coefficient FLOAT NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
);

CREATE TABLE product_workshop (
	id INTEGER NOT NULL, 
	product_id INTEGER NOT NULL, 
	workshop_id INTEGER NOT NULL, 
	production_time FLOAT NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(product_id) REFERENCES product (id), 
	FOREIGN KEY(workshop_id) REFERENCES workshop (id)
);

CREATE TABLE user (
	id INTEGER NOT NULL, 
	role VARCHAR(50) NOT NULL, 
	full_name VARCHAR(200) NOT NULL, 
	login VARCHAR(150) NOT NULL, 
	password VARCHAR(100) NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (login)
);

CREATE TABLE workshop (
	id INTEGER NOT NULL, 
	name VARCHAR(200) NOT NULL, 
	workshop_type VARCHAR(100) NOT NULL, 
	worker_count INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
);

INSERT INTO material_type (id, name, loss_percentage) VALUES (1, 'Мебельный щит из массива дерева', 0.008);
INSERT INTO material_type (id, name, loss_percentage) VALUES (2, 'Ламинированное ДСП', 0.007);
INSERT INTO material_type (id, name, loss_percentage) VALUES (3, 'Фанера', 0.0055);
INSERT INTO material_type (id, name, loss_percentage) VALUES (4, 'МДФ', 0.003);

INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (1, 1549922, 'Комплект мебели для гостиной Ольха горная', 1, 160507, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (2, 1018556, 'Стенка для гостиной Вишня темная', 1, 216907, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (3, 3028272, 'Прихожая Венге Винтаж', 2, 24970, 2);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (4, 3029272, 'Тумба с вешалкой Дуб натуральный', 2, 18206, 2);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (5, 3028248, 'Прихожая-комплект Дуб темный', 2, 177509, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (6, 7118827, 'Диван-кровать угловой Книжка', 3, 85900, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (7, 7137981, 'Диван модульный Телескоп', 3, 75900, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (8, 7029787, 'Диван-кровать Соло', 3, 120345, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (9, 7758953, 'Детский диван Выкатной', 3, 25990, 3);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (10, 6026662, 'Кровать с подъемным механизмом с матрасом 1600х2000 Венге', 4, 69500, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (11, 6159043, 'Кровать с матрасом 90х2000 Венге', 4, 55600, 2);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (12, 6588376, 'Кровать универсальная Дуб натуральный', 4, 37900, 2);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (13, 6758375, 'Кровать с ящиками Ясень белый', 4, 46750, 3);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (14, 2759324, 'Шкаф-купе 3-х дверный Сосна белая', 5, 131560, 2);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (15, 2118827, 'Стеллаж Бук натуральный', 5, 38700, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (16, 2559898, 'Шкаф 4 дверный с ящиками Ясень серый', 5, 160151, 3);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (17, 2259474, 'Шкаф-пенал Береза белый', 5, 40500, 3);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (18, 4115947, 'Комод 6 ящиков Вишня светлая', 6, 61235, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (19, 4033136, 'Комод 4 ящика Вишня светлая', 6, 41200, 1);
INSERT INTO product (id, article, name, product_type_id, min_cost, main_material_id) VALUES (20, 4028048, 'Тумба под ТВ ', 6, 12350, 4);

INSERT INTO product_type (id, name, coefficient) VALUES (1, 'Гостиные', 3.5);
INSERT INTO product_type (id, name, coefficient) VALUES (2, 'Прихожие', 5.6);
INSERT INTO product_type (id, name, coefficient) VALUES (3, 'Мягкая мебель', 3.0);
INSERT INTO product_type (id, name, coefficient) VALUES (4, 'Кровати', 4.7);
INSERT INTO product_type (id, name, coefficient) VALUES (5, 'Шкафы', 1.5);
INSERT INTO product_type (id, name, coefficient) VALUES (6, 'Комоды', 2.3);

INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (1, 10, 8, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (2, 20, 8, 2.7);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (3, 6, 9, 4.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (4, 7, 9, 4.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (5, 8, 9, 4.7);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (6, 9, 9, 4.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (7, 11, 9, 5.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (8, 2, 10, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (9, 3, 10, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (10, 5, 10, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (11, 10, 10, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (12, 14, 10, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (13, 20, 10, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (14, 1, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (15, 2, 4, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (16, 3, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (17, 4, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (18, 5, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (19, 6, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (20, 7, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (21, 8, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (22, 9, 4, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (23, 10, 4, 0.6);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (24, 11, 4, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (25, 12, 4, 0.8);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (26, 13, 4, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (27, 14, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (28, 15, 4, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (29, 16, 4, 1.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (30, 17, 4, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (31, 18, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (32, 19, 4, 0.4);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (33, 20, 4, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (34, 1, 6, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (35, 2, 6, 0.4);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (36, 5, 6, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (37, 6, 6, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (38, 7, 6, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (39, 8, 6, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (40, 9, 6, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (41, 10, 6, 0.4);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (42, 13, 6, 1.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (43, 15, 6, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (44, 17, 6, 2.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (45, 18, 6, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (46, 19, 6, 0.4);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (47, 20, 6, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (48, 1, 1, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (49, 2, 1, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (50, 5, 1, 1.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (51, 8, 1, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (52, 14, 1, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (53, 15, 1, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (54, 20, 1, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (55, 1, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (56, 2, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (57, 3, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (58, 4, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (59, 5, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (60, 6, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (61, 7, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (62, 8, 3, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (63, 9, 3, 0.7);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (64, 10, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (65, 11, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (66, 12, 3, 1.1);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (67, 13, 3, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (68, 14, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (69, 15, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (70, 16, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (71, 17, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (72, 18, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (73, 19, 3, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (74, 20, 3, 0.6);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (75, 1, 2, 0.4);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (76, 2, 2, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (77, 5, 2, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (78, 8, 2, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (79, 14, 2, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (80, 15, 2, 0.7);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (81, 20, 2, 0.4);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (82, 2, 11, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (83, 3, 11, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (84, 5, 11, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (85, 6, 11, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (86, 7, 11, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (87, 12, 11, 0.8);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (88, 13, 11, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (89, 14, 11, 1.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (90, 15, 11, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (91, 16, 11, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (92, 18, 11, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (93, 20, 11, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (94, 1, 7, 1.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (95, 2, 7, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (96, 5, 7, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (97, 7, 7, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (98, 8, 7, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (99, 9, 7, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (100, 15, 7, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (101, 16, 7, 1.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (102, 17, 7, 3.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (103, 18, 7, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (104, 19, 7, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (105, 1, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (106, 2, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (107, 5, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (108, 6, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (109, 7, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (110, 15, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (111, 18, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (112, 19, 5, 2.0);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (113, 1, 12, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (114, 4, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (115, 5, 12, 0.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (116, 6, 12, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (117, 7, 12, 0.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (118, 8, 12, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (119, 9, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (120, 10, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (121, 11, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (122, 12, 12, 0.3);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (123, 13, 12, 0.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (124, 14, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (125, 15, 12, 0.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (126, 16, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (127, 17, 12, 0.5);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (128, 18, 12, 0.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (129, 19, 12, 0.2);
INSERT INTO product_workshop (id, product_id, workshop_id, production_time) VALUES (130, 20, 12, 0.3);

INSERT INTO user (id, role, full_name, login, password) VALUES (1, 'Администратор', 'Никифорова Весения Николаевна', '94d5ous@gmail.com', 'uzWC67');
INSERT INTO user (id, role, full_name, login, password) VALUES (2, 'Администратор', 'Сазонов Руслан Германович', 'uth4iz@mail.com', '2L6KZG');
INSERT INTO user (id, role, full_name, login, password) VALUES (3, 'Администратор', 'Одинцов Серафим Артёмович', 'yzls62@outlook.com', 'JlFRCZ');
INSERT INTO user (id, role, full_name, login, password) VALUES (4, 'Менеджер', 'Степанов Михаил Артёмович', '1diph5e@tutanota.com', '8ntwUp');
INSERT INTO user (id, role, full_name, login, password) VALUES (5, 'Менеджер', 'Ворсин Петр Евгеньевич', 'tjde7c@yahoo.com', 'YOyhfR');
INSERT INTO user (id, role, full_name, login, password) VALUES (6, 'Менеджер', 'Старикова Елена Павловна', 'wpmrc3do@tutanota.com', 'RSbvHv');
INSERT INTO user (id, role, full_name, login, password) VALUES (7, 'Авторизированный клиент', 'Михайлюк Анна Вячеславовна', '5d4zbu@tutanota.com', 'rwVDh9');
INSERT INTO user (id, role, full_name, login, password) VALUES (8, 'Авторизированный клиент', 'Ситдикова Елена Анатольевна', 'ptec8ym@yahoo.com', 'LdNyos');
INSERT INTO user (id, role, full_name, login, password) VALUES (9, 'Авторизированный клиент', 'Ворсин Петр Евгеньевич', '1qz4kw@mail.com', 'gynQMT');
INSERT INTO user (id, role, full_name, login, password) VALUES (10, 'Авторизированный клиент', 'Старикова Елена Павловна', '4np6se@mail.com', 'AtnDjr');

INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (1, 'Проектный', 'Проектирование', 4);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (2, 'Расчетный', 'Проектирование', 5);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (3, 'Раскроя', 'Обработка', 5);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (4, 'Обработки', 'Обработка', 6);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (5, 'Сушильный', 'Сушка', 3);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (6, 'Покраски', 'Обработка', 5);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (7, 'Столярный', 'Обработка', 7);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (8, 'Изготовления изделий из искусственного камня и композитных материалов', 'Обработка', 3);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (9, 'Изготовления мягкой мебели', 'Обработка', 5);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (10, 'Монтажа стеклянных, зеркальных вставок и других изделий', 'Сборка', 2);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (11, 'Сборки', 'Сборка', 6);
INSERT INTO workshop (id, name, workshop_type, worker_count) VALUES (12, 'Упаковки', 'Сборка', 4);

COMMIT;