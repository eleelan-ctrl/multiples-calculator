while True:
    def multiples_calculator(factor):
        multiples = []
        multiplier = 1
        
        while multiplier <= 12:
            multiples.append(factor*multiplier)
            multiplier += 1
            
        return ", ".join(map(str, multiples))
    
    def main():
        try:
            print(multiples_calculator(float(input("Input a factor and see its multiples from 1-12! "))))
        except ValueError:
            print("Invalid! Try again!")
    
    main()