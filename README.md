# Little Lemon Restaurant Website

A Django project for the Little Lemon restaurant website – Peer Review Assignment.

## Project Description

This website was built as part of a Django course and includes the following features:
- Homepage with navigation menu
- About page with restaurant information
- Menu page displaying a list of menu items (alphabetically ordered)
- Detail page for each menu item
- Booking page for reservations
- Footer displayed on all pages

## Main Features

- Navigation menu on the homepage (Home, About, Menu, Book)
- Menu items displayed in alphabetical order
- Each menu item shows its price
- Clicking a menu item opens its detail page
- Detail page displays name, price, description, and image
- Footer available on every page

## System Requirements

- Python 3.8 or higher
- Django 4.2 or higher
- Pillow (for image uploads)

## Installation and Running the Project

### 1. Install Dependencies

```bash
pip install django pillow
````

### 2. Set Up the Database

```bash
cd littlelemon
python manage.py makemigrations
python manage.py migrate
```

### 3. Create a Superuser for Admin Access

```bash
python manage.py createsuperuser
```

Follow the prompts to create a username and password.

### 4. Run the Development Server

```bash
python manage.py runserver
```

### 5. Access the Website

* Website: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* Admin Panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
* Menu Page: [http://127.0.0.1:8000/menu/](http://127.0.0.1:8000/menu/)
* Menu Item Detail Page: [http://127.0.0.1:8000/menu_item/1/](http://127.0.0.1:8000/menu_item/1/)

## Adding Menu Items

1. Log in to the Admin Panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
2. Click **Menu Items**
3. Click **Add Menu Item**
4. Fill in the form:

   * **Name**: Menu item name (e.g., Greek Salad)
   * **Price**: Item price (e.g., 12.00)
   * **Description**: Full description
   * **Image**: Upload an image (optional)
5. Click **Save**

## Sample Menu Items

**Greek Salad** – $12.00
Our famous Greek salad of crispy lettuce, peppers, olives, and our Chicago-style feta cheese. Garnished with crispy onion and salty capers.

**Bruschetta** – $8.50
Grilled bread rubbed with garlic and topped with diced tomatoes, fresh basil, and olive oil.

**Lemon Dessert** – $7.00
This comes straight from grandma's recipe book. Every last ingredient has been sourced and is as authentic as can be imagined.

**Pasta Carbonara** – $14.50
Classic Italian pasta with eggs, cheese, pancetta, and black pepper.

**Grilled Fish** – $18.00
Fresh catch of the day grilled to perfection with lemon and herbs.

## Project Structure

```text
littlelemon/
├── manage.py
├── db.sqlite3
├── littlelemon/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── restaurant/
    ├── __init__.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    ├── tests.py
    ├── migrations/
    ├── templates/
    │   └── restaurant/
    │       ├── base.html
    │       ├── home.html
    │       ├── about.html
    │       ├── menu.html
    │       ├── menu_item.html
    │       └── book.html
    └── static/
        └── restaurant/
            ├── css/
            │   └── style.css
            └── images/
                ├── logo.png
                ├── logo.svg
                └── default-dish.svg
```

## Testing

```bash
python manage.py test restaurant
```

## Troubleshooting

### Error: No such table: restaurant_menuitem

```bash
python manage.py makemigrations
python manage.py migrate
```

### Images not displaying

Make sure the `media` folder exists and `MEDIA_URL` is properly configured in `settings.py`.

### CSS not loading

```bash
python manage.py collectstatic
```

## Peer Review Criteria

1. The homepage contains a menu link that loads the menu page
2. The menu page displays a list of menu items
3. Menu items are displayed in alphabetical order
4. Each menu item is displayed with its associated price
5. Menu items can be clicked to navigate to the menu item detail page
6. The menu item page displays all relevant information for the selected item
7. The website includes a footer section

## License

This project was created for educational purposes as part of a Django course.

## Contact

For questions or feedback, please contact via the Coursera platform.

```

Kalau ini masih **nggak sesuai standar README yang kamu mau** (Coursera / kampus / GitHub showcase), bilang aja — kita rapihin **sekali jadi, final boss** 😤💪
```