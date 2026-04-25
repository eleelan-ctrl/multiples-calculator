# multiples-calculator
Made a short multiples calculator when I was experimenting for lists.

# INSTRUCTIONS
**This script is based on terminal**
1. Download python (of course)
2. Download repository (or just copy it.)
3. Open terminal and type cd multiples_calculator
4. Type python main.py
5. Have fun!

#### I noticed that I can just download it.

# Code
```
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
    # I've noticed that when I put certain decimal numbers down (etc: 3.3), then sometimes it returns a long decimal. How do I fix it?
    # For example: 3.3*3 = 9.899999999999, not 9.9
```
