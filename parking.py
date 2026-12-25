

# تعرفه‌های پارکینگ
FREE_MINUTE = 15
FIRST_HOUR = 20_000
NEXT_HOUR = 15_000
DAILY_CAP = 150_000

# آمار خودروها و درآمد
countOfAllCars = 0
countOfFreeCars = 0
totalIncome = 0
highestPark = 0
highestCarPlate = None
avgTotalIncome = 0

os.system("cls")
print("=" * 46)
print("     Welcome To Parking Calculator app")
print("=" * 46)

# دریافت پلاک‌ها تا زمان ورود «end»
while True:
    userInputPlate = input("Enter the vehicle’s license plate number: ")

    if userInputPlate == "end":
        # نمایش نتیجه و پایان برنامه
        if countOfAllCars == 0:
            print("No cars were recorded.")
        else:
            os.system("cls")
            print("=" * 46)
            print("     Result")
            print("=" * 46)

            print(
                f"Count of all Cars: {countOfAllCars}\t|\tCount Of Free Cars: {countOfFreeCars}\t|\t totalIncome: {totalIncome}"
            )
            print(f"Highest Income: {highestPark} and his plate: {highestCarPlate}")
            print(
                f"avg With FreeCars: {(totalIncome / countOfAllCars):.2f} \t without FreeCars: {(totalIncome / (countOfAllCars - countOfFreeCars)):.2f}"
            )
            print("=" * 46)
        break

    # بررسی خالی نبودن پلاک
    elif userInputPlate != "" and userInputPlate != " ":
        while True:
            userInputMinOfCar = input(
                "Please enter how long the vehicle will be parked: "
            )

            # مدت‌زمان باید عدد صحیح مثبت باشد
            if userInputMinOfCar.isdecimal() and int(userInputMinOfCar) > 0:
                userInputMinOfCar = int(userInputMinOfCar)
                countOfAllCars += 1

                # محاسبه هزینه برای توقف بیشتر از زمان رایگان
                if userInputMinOfCar > FREE_MINUTE:
                    # تبدیل دقیقه به ساعت، با گرد کردن رو به بالا
                    userInputMinOfCar = (userInputMinOfCar + 59) // 60

                    if userInputMinOfCar == 1:
                        print(f"Plate: {userInputPlate} Min {userInputMinOfCar}")
                        input(f"Your Parking Cost {FIRST_HOUR} IRT")
                        totalIncome += FIRST_HOUR

                        # ثبت بیشترین هزینه
                        if _tmpOfCurrentVehicle > highestPark:
                            highestPark = _tmpOfCurrentVehicle
                            highestCarPlate = userInputPlate
                    else:
                        # هزینه ساعت اول به‌علاوه ساعت‌های بعدی
                        _tmpOfCurrentVehicle = FIRST_HOUR + (
                            (userInputMinOfCar - 1) * NEXT_HOUR
                        )

                        # اعمال سقف هزینه روزانه
                        if _tmpOfCurrentVehicle < DAILY_CAP:
                            print(f"Plate: {userInputPlate} Min {userInputMinOfCar}")
                            input(f"Your Parking Cost: {_tmpOfCurrentVehicle} IRT")
                            totalIncome += _tmpOfCurrentVehicle
                            if _tmpOfCurrentVehicle > highestPark:
                                highestPark = _tmpOfCurrentVehicle
                                highestCarPlate = userInputPlate
                        else:
                            input(f"You Reached Max Payment You Must Pay 150000 IRT")
                            totalIncome += DAILY_CAP
                            if _tmpOfCurrentVehicle > highestPark:
                                highestPark = _tmpOfCurrentVehicle
                                highestCarPlate = userInputPlate
                else:
                    # توقف در محدوده رایگان
                    countOfFreeCars += 1
                    print(f"Plate: {userInputPlate} Min {userInputMinOfCar}")
                    input("Your Parking Is Free Ejoy")

                break
            else:
                # درخواست دوباره در صورت ورود زمان نامعتبر
                print("\033[0;31m", end="")
                input("Please enter a valid positive number.")
                print("\033[0m", end="")
                print("\033[2A", end="")
                print("\033[J", end="")
    else:
        # درخواست دوباره در صورت ورود پلاک خالی
        print("\033[0;31m", end="")
        input("Please enter a valid license plate number.")
        print("\033[0m", end="")
        print("\033[2A", end="")
        print("\033[J", end="")
