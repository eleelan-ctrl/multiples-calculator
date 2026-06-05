while True:
    def multiples_calculator(factor):
        multiples = []
        
        for i in range(1,13):
            # multiplies factor to counter
            multiples.append(factor*i)

        # turns every item in multiples list into a string and adds a commma in between
        return ", ".join(map(str, multiples))
    
    def main():
        try:
            print(multiples_calculator(float(input("Input a factor and see its multiples from 1-12! "))))
        except ValueError:
            print("Invalid! Try again!")
    
    main()
