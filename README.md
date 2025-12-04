# Money Tracker


[![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Vue.js](https://img.shields.io/badge/Vue.js-42B883?style=flat&logo=vuedotjs&logoColor=white)](https://vuejs.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat&logo=nodedotjs&logoColor=white)](https://nodejs.org/)




A **Money Tracker Application** built using **Vue.js** for the frontend, **Flask** for the  backend, and **MySQL** as the database.  
This Application helps Users manage and track their transactions, including adding, updating, deleting, and filtering transactions based on category and date range.

---


## 📑 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Endpoints](#endpoints)

---

## ✨ Features

- **Transaction Management**: Add, update, and delete transactions.
- **Transaction Filtering**: Filter transactions by category and date range.
- **Category Total**: View the total amount spent per category.
- **Responsive Design**: A clean and responsive UI built with Vue.js.

---

## 📂 Project Structures

### root

```
.
├── backend
├── frontend
└── README.md
```

### Backend

```
.
├── app
│   ├── __init__.py
│   ├── .env
│   ├── config.py
│   ├── models.py
│   └── routes.py
├── requirements.txt
└── run.py
```

### Frontend

```
.
├── public
├── src
│   ├── assets
│   ├── components
│   │   ├── LoginForm.vue
│   │   ├── TransactionCard.vue
│   │   └── TransactionForm.vue
│   ├── router
│   │   └── index.js
│   ├── stores
│   │   └── TransactionStore.js
│   ├── views
│   │   ├── LoginView.vue
│   │   ├── DashboardView.vue
│   │   └── TransactionView.vue
│   ├── App.vue
│   └── main.js
├── .gitignore
├── .babel.config.js
├── jsconfig.json
├── package-lock.json
├── package.json
└── vue.config.js
```

---

## 🚀 Getting Started

### Tech Stack

- **Frontend**: Vue.js
- **Backend**: Flask (Python)
- **Database**: MySQL

### Installation

#### Backend (Flask + MySQL)

##### Database Configuration

###### How To:

First, create the database (in MySQL Command Line Client):

```
CREATE transaction_db;
```

Then open your Command Prompt and run:

```
cd path\to\file\money-tracker\backend\data
mysql -u your_user -p transaction_db < "transaction_db.sql"
```

Or:

```
mysql -u your_user -p transaction_db < "path/to/file/money-tracker/backend/data/transaction_db.sql"
```
After running this, `transaction_db.sql` will be imported into newly created `transaction_db`.

**NOTE**:   
This project uses **MySQL 8.0**, and the SQL file uses the collation `utf8mb4_0900_ai_ci`.
If you're NOT using MySQL 8.0, change the collation inside `transaction_db.sql`:

```
ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
```

replace the collation with:

```
utf8mb4_general_ci
```

Next your .env file in `backend\app`:

```
MYSQL_HOST=localhost
MYSQL_USER=user # match your local MySQL user
MYSQL_PASSWORD=password // match your local MySQL password
MYSQL_DB=transaction_db
```

#### Run Backend

1. Create and activate a virtual environment::

```
python -m venv venv
source venv/bin/activate # Windows: `venv\Scripts\activate`
```

2. Install required dependencies:

```
pip install -r requirements.txt
```

3. Run the Flask application:

```
flask run # atau python -m run / python run.py
```

4. Backend API will be available at:  
http://localhost:5000/api/transactions

#### Frontend

1. Navigate to the frontend folder:

```
cd frontend
```

Make sure you are in the root directory where the README.md is located.

2. Install dependencies:

```
npm install
```

2. Run the Vue.js development server:

```
npm run serve
```
---

## 🔌Endpoints

### Get All Transactions
- **GET**: `/api/transactions`
- **Response**: JSON array of transactions.

### Add Transaction
- **POST** `/api/transactions`
- **Body Parameters**:
- `category`
- `amount`
- `description`
- `date`
- **Response**: JSON confirmation message.

### Update Transaction
- **PUT** `/api/transactions/<transaction_id>`
- **Body Parameters**:
- `category`
- `amount`
- `description`
- `date`
- **Response**: JSON confirmation message.

### Delete Transaction
- **DELETE** `/api/transactions/<transaction_id>`
- **Response**: JSON confirmation message.

### Get Category Total
- **GET** `/api/transactions/category-total`
- **Query params**:
- **categoryId**
- **Response**: Total amount for the selected category.

### Filter Transactions
- **GET** `/api/transactions/filter`
- **Query params**:
- **category** (list)
- **startDate**
- **endDate**
- **Response**: Filtered JSON array of transactions.

---

## 👤 Author

Name: Jason Yehezkiel  
NIM: 191900531  
University: Calvin Institute of Technology