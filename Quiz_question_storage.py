quiz = []
while True:
    print("====== Quiz Question Storage ======")
    print("1. Add Question")
    print("2. View Question")
    print("3. Search Question")
    print("4. Count Question")
    print("5. Exit")
    Choice = int(input("Enter your Choice:"))
    if Choice == 1:
        def add_question():
            Q = input("Enter the Q:")
            ans = input("Enter the answer:")
            quiz.append((Q, ans))
            
            print("✅ Question added Succesfully!!")
        add_question()
    elif Choice == 2:
        def view_question():
            if not quiz:
                print("❌ No.question available!")  
            else:
                print("===== Quiz Question =====")    
        view_question()
        for item in quiz       :
            print("Question:", item[0])
            print("Answer:",  item[1])
            print()
    elif Choice == 3:
        def search_question():
            Q = input("Enter the Q:")
            found = False
            for item in quiz:
                if Q == item[0]:
                    print("✅ Q found!")
                    print("Answer:", item[1])
                    found = True
                    break

            if not found:
                print("❌ Q not found!")
        search_question()
    elif Choice == 4:
        def count_question():
            print("Total Q =", len(quiz))
        count_question()
    elif Choice == 5:
        print("🙏 Thankyou for using Quiz Question Storage system ")
        break