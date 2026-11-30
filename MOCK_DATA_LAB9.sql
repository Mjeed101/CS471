insert into usermodule_publisher (name, location) values ('Pearson', 'London');
insert into usermodule_publisher (name, location) values ('O''Reilly Media', 'Sebastopol');
insert into usermodule_publisher (name, location) values ('Wiley', 'Hoboken');
insert into usermodule_publisher (name, location) values ('Jarir Bookstore', 'Riyadh');

insert into usermodule_author (name, DOB) values ('Robert Martin', '1952-12-05');
insert into usermodule_author (name, DOB) values ('Martin Fowler', '1963-12-18');
insert into usermodule_author (name, DOB) values ('Andriy Burkov', '1980-03-14');
insert into usermodule_author (name, DOB) values ('Jez Humble', '1978-07-22');
insert into usermodule_author (name, DOB) values ('David Farley', '1965-01-10');
insert into usermodule_author (name, DOB) values ('Sara Ali', '1990-05-30');

insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Clean Code', 120.0, 30, '2008-08-01 00:00:00', 5, 1);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Refactoring', 95.5, 3, '1999-07-08 00:00:00', 4, 1);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Continuous Delivery', 110.0, 2, '2010-07-27 00:00:00', 4, 1);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Learning Python', 75.0, 50, '2013-06-12 00:00:00', 3, 2);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('The Hundred-Page ML Book', 45.0, 25, '2019-01-13 00:00:00', 5, 2);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Django for Beginners', 60.0, 4, '2018-03-20 00:00:00', 2, 2);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Head First Java', 55.0, 40, '2003-02-09 00:00:00', 4, 3);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Database Systems', 130.0, 1, '2001-09-15 00:00:00', 3, 3);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Web Programming', 35.0, 60, '2015-11-01 00:00:00', 1, 4);
insert into usermodule_book (title, price, quantity, pubdate, rating, publisher_id) values ('Data Science Basics', 88.0, 15, '2020-04-04 00:00:00', 4, 4);

insert into usermodule_book_authors (book_id, author_id) values (1, 1);
insert into usermodule_book_authors (book_id, author_id) values (2, 2);
insert into usermodule_book_authors (book_id, author_id) values (3, 4);
insert into usermodule_book_authors (book_id, author_id) values (3, 5);
insert into usermodule_book_authors (book_id, author_id) values (4, 6);
insert into usermodule_book_authors (book_id, author_id) values (5, 3);
insert into usermodule_book_authors (book_id, author_id) values (6, 6);
insert into usermodule_book_authors (book_id, author_id) values (7, 2);
insert into usermodule_book_authors (book_id, author_id) values (8, 1);
insert into usermodule_book_authors (book_id, author_id) values (8, 2);
insert into usermodule_book_authors (book_id, author_id) values (9, 6);
insert into usermodule_book_authors (book_id, author_id) values (10, 3);
