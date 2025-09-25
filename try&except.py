try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
    print("Result:", result)

except Exception as e:
    # Catch *any* exception
    print("Error:", e)

finally:
    print("Program finished.")
