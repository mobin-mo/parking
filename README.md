# parking
# 🅿️ Parking Calculator (Python)

A simple command-line parking fee calculator built with Python. This application calculates parking fees based on parking duration, applies a free parking period, enforces a daily payment limit, and displays parking statistics and income reports.

## ✨ Features

- 🚗 Record vehicle license plate numbers.
- ⏱️ Calculate parking fees based on parking duration.
- 🆓 Provide 15 minutes of free parking.
- 💰 Calculate parking fees using hourly rates.
- 📈 Apply a maximum daily parking fee.
- 🏆 Track the highest parking fee and its vehicle plate number.
- 📊 Display parking statistics and total income.
- 🧮 Calculate average income per registered vehicle.
- ✅ Validate parking duration and license plate input.
- 🚪 Finish the program by entering `end`.

## 💵 Parking Fee Rules

| Parking Duration | Fee |
|------------------|-----|
| 15 minutes or less | Free |
| First hour (after free period) | 20,000 IRT |
| Each additional hour | 15,000 IRT |
| Daily maximum fee | 150,000 IRT |

**Note:** Parking time is rounded up to the next full hour after the free period.

## 📊 Statistics

At the end of the program, the application displays:

- Total number of registered vehicles.
- Number of vehicles with free parking.
- Total parking income.
- Highest parking fee and corresponding license plate.
- Average income per registered vehicle.
- Average income per paying vehicle.

## 🛠️ Technologies Used

- Python 3
- Variables and data types
- While loops
- Conditional statements
- Input validation
- Arithmetic operations
- String formatting
- OS module
- ANSI escape sequences

## 📋 Requirements

- Python 3.10 or higher.
- A terminal or command-line interface.

## 🚀 Installation & Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   ```

2. Navigate to the project directory:

   ```bash
   cd YOUR-REPOSITORY
   ```

3. Run the program:

   ```bash
   python parking.py
   ```

## 📖 How It Works

1. Start the application.
2. Enter the vehicle's license plate number.
3. Enter the parking duration in minutes.
4. The program calculates the parking fee.
5. The vehicle information and payment are processed.
6. Enter `end` to finish the program and display the final statistics.

## 🎯 Project Goal

This project was developed as a Python programming exercise to practice:

- Variables and data management.
- Loops and conditional logic.
- User input and validation.
- Mathematical calculations.
- Tracking statistics.
- Working with Python modules.
- Formatting console output.

## 🔮 Future Improvements

- Store parking records in a file.
- Add vehicle entry and exit timestamps.
- Support different vehicle categories.
- Generate detailed parking reports.
- Add a graphical user interface (GUI).
- Improve input validation and error handling.

## 👨‍💻 Author

**Mobin Shamaei**

---

# 🇮🇷 نسخه فارسی | ترجمه فارسی

# 🅿️ محاسبه‌گر هزینه پارکینگ (پایتون)

یک برنامه ساده محاسبه هزینه پارکینگ مبتنی بر خط فرمان که با زبان برنامه‌نویسی پایتون ساخته شده است.

این برنامه هزینه پارکینگ را بر اساس مدت‌زمان توقف خودرو محاسبه می‌کند، ۱۵ دقیقه پارک رایگان در نظر می‌گیرد، سقف هزینه روزانه را اعمال می‌کند و در پایان آمار و گزارش درآمد پارکینگ را نمایش می‌دهد.

## ✨ امکانات

- 🚗 ثبت شماره پلاک خودروها.
- ⏱️ محاسبه هزینه پارکینگ بر اساس مدت‌زمان توقف.
- 🆓 ارائه ۱۵ دقیقه پارک رایگان.
- 💰 محاسبه هزینه بر اساس تعرفه ساعتی.
- 📈 اعمال حداکثر هزینه روزانه.
- 🏆 شناسایی بیشترین هزینه پارکینگ و شماره پلاک مربوط به آن.
- 📊 نمایش آمار خودروها و درآمد کل.
- 🧮 محاسبه میانگین درآمد به ازای خودروهای ثبت‌شده.
- ✅ بررسی معتبر بودن مدت‌زمان توقف و شماره پلاک.
- 🚪 پایان دادن به برنامه با وارد کردن دستور `end`.

## 💵 قوانین تعرفه پارکینگ

| مدت‌زمان توقف | هزینه |
|---------------|-------|
| ۱۵ دقیقه یا کمتر | رایگان |
| ساعت اول (پس از زمان رایگان) | ۲۰,۰۰۰ تومان |
| هر ساعت اضافه | ۱۵,۰۰۰ تومان |
| حداکثر هزینه روزانه | ۱۵۰,۰۰۰ تومان |

**نکته:** پس از زمان رایگان، مدت‌زمان توقف به ساعت کامل بعدی گرد می‌شود.

## 📊 آمار و گزارش‌ها

در پایان اجرای برنامه، اطلاعات زیر نمایش داده می‌شوند:

- تعداد کل خودروهای ثبت‌شده.
- تعداد خودروهایی که از پارک رایگان استفاده کرده‌اند.
- مجموع درآمد پارکینگ.
- بیشترین هزینه پرداخت‌شده به همراه شماره پلاک خودرو.
- میانگین درآمد به ازای تمام خودروهای ثبت‌شده.
- میانگین درآمد به ازای خودروهای پرداخت‌کننده.

## 🛠️ تکنولوژی‌های استفاده‌شده

- Python 3
- متغیرها و انواع داده
- حلقه‌های While
- دستورات شرطی
- اعتبارسنجی ورودی‌ها
- عملیات ریاضی
- قالب‌بندی رشته‌ها
- ماژول OS
- دستورات ANSI برای قالب‌بندی خروجی ترمینال

## 📋 پیش‌نیازها

- نصب Python نسخه 3.10 یا بالاتر.
- داشتن ترمینال یا محیط خط فرمان.

## 🚀 نصب و اجرا

۱. ابتدا مخزن پروژه را دریافت کنید:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

۲. وارد پوشه پروژه شوید:

```bash
cd YOUR-REPOSITORY
```

۳. برنامه را اجرا کنید:

```bash
python parking.py
```

## 📖 نحوه عملکرد برنامه

۱. برنامه را اجرا کنید.

۲. شماره پلاک خودرو را وارد کنید.

۳. مدت‌زمان توقف خودرو را بر حسب دقیقه وارد کنید.

۴. برنامه هزینه پارکینگ را محاسبه می‌کند.

۵. اطلاعات خودرو و مبلغ پرداختی ثبت و پردازش می‌شوند.

۶. برای پایان برنامه و مشاهده گزارش نهایی، عبارت `end` را وارد کنید.

## 🎯 هدف پروژه

این پروژه به‌عنوان یک تمرین برنامه‌نویسی پایتون توسعه داده شده است تا مفاهیم زیر تمرین شوند:

- متغیرها و مدیریت داده‌ها.
- حلقه‌ها و منطق شرطی.
- دریافت ورودی و اعتبارسنجی آن.
- محاسبات ریاضی.
- ثبت و محاسبه آمار.
- کار با ماژول‌های پایتون.
- قالب‌بندی خروجی در محیط ترمینال.

## 🔮 امکانات پیشنهادی برای نسخه‌های آینده

- ذخیره اطلاعات پارکینگ در فایل.
- ثبت زمان ورود و خروج خودروها.
- پشتیبانی از دسته‌بندی‌های مختلف خودرو.
- تولید گزارش‌های دقیق‌تر از درآمد پارکینگ.
- افزودن رابط کاربری گرافیکی (GUI).
- بهبود اعتبارسنجی ورودی‌ها و مدیریت خطاها.

## 👨‍💻 سازنده

**مبین شمائی**

---

⭐ اگر این پروژه برای شما مفید بود، با دادن یک ستاره (Star) از آن حمایت کنید!
