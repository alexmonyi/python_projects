# ====================================================================
# OBJECT-ORIENTED PROGRAMMING FOR KIDS (Ages 6-9)
# 90-Minute Lesson Plan with Full Script
# Theme: "The Magical Pet Shop" 🐾
# ====================================================================

# ====================================================================
# LESSON STRUCTURE:
# Part 1 (0-15 min): Story Introduction & Concept (No Code)
# Part 2 (15-35 min): Creating Our First Class - The Dog
# Part 3 (35-55 min): Making Multiple Dogs - Objects/Instances
# Part 4 (55-70 min): Adding Cats - Second Class
# Part 5 (70-85 min): Fun Challenge Time
# Part 6 (85-90 min): Celebration & Review
# ====================================================================


# ====================================================================
# PART 1: STORY INTRODUCTION (0-15 minutes)
# ====================================================================

"""
TEACHER SCRIPT:
--------------
"Hello amazing coders! Today we're going to learn something SUPER cool 
called Object-Oriented Programming. But don't worry about that big name!

Let me tell you a story...

Imagine you own a MAGICAL PET SHOP! 🏪✨

In your pet shop, you have lots of different pets - dogs, cats, birds, 
and more! Now, think about this:

- Every dog has a NAME, right? Like "Buddy" or "Max"
- Every dog has a COLOR - brown, white, spotted
- Every dog can DO things - they can BARK, they can RUN, they can WAG their tail

But here's the cool part: You don't create each dog from scratch every time!
You have a special RECIPE or BLUEPRINT that says:
'This is what ALL dogs should have and what ALL dogs can do!'

In coding, we call that blueprint a CLASS! 🎨

And when you use that blueprint to make an actual dog named "Buddy"? 
That actual dog is called an OBJECT!

So today, we're going to:
1. Create a DOG blueprint (a class)
2. Use it to make REAL dogs (objects)
3. Create a CAT blueprint too!
4. Watch our pets do fun things!

Ready? Let's code! 🚀"

[Show them a simple drawing on paper/whiteboard:
 Blueprint labeled "DOG CLASS" with: name, color, bark(), run()
 Then show 3 dogs: Buddy, Max, Bella - all made from same blueprint]
"""


# ====================================================================
# PART 2: CREATING OUR FIRST CLASS - THE DOG (15-35 minutes)
# ====================================================================

"""
TEACHER SCRIPT:
--------------
"Okay! Let's open Python and create our DOG blueprint!
Watch carefully as I type each line, and I'll explain what it does."
"""

# Step 1: Start the class
class Dog:
    # This line says: "I'm creating a blueprint called Dog"
    # The word "class" means "blueprint"
    # "Dog" is the name we chose (always start with a capital letter!)
    # The colon : means "here comes the recipe!"
    
    """
    TEACHER: "See that word 'class'? That's our magic word that says 
    'I'm making a blueprint!' And we named it 'Dog' with a capital D.
    The colon at the end is like saying 'Here's what's in the blueprint!'"
    """
    
    # Step 2: The __init__ method (The Birth Certificate!)
    def __init__(self, name, color):
        # This is a SPECIAL function called "init" (short for initialize)
        # It runs AUTOMATICALLY when we create a new dog
        # Think of it as filling out the dog's birth certificate!
        
        # "self" means "this specific dog we're creating"
        # "name" is what we'll call our dog
        # "color" is what color our dog will be
        
        """
        TEACHER: "Whoa! What's that weird __init__ thing?
        
        Those double underscores __ on each side make it MAGICAL! ✨
        This is the function that runs when a new dog is BORN!
        
        Let's break it down:
        - 'def' means we're making a function (a set of instructions)
        - '__init__' is the special name for 'birth certificate maker'
        - 'self' means 'the dog we're making right now'
        - 'name' and 'color' are things we need to tell it when making a dog
        
        It's like saying: 'When you make a dog, tell me its name and color!'"
        """
        
        self.name = name
        # This line says: "Take the name we were given, and save it 
        # as THIS dog's name"
        # self.name means "this dog's name"
        # The = sign means "make it equal to"
        
        """
        TEACHER: "See 'self.name = name'? 
        
        The 'name' on the RIGHT is what someone tells us
        The 'self.name' on the LEFT is where we SAVE it
        
        It's like putting a name tag on the dog! 🏷️"
        """
        
        self.color = color
        # Same thing! Save the color as THIS dog's color
        
        """
        TEACHER: "And 'self.color = color' does the same thing for color!
        Now this dog will remember its color forever!"
        """
        
        # Let's add one more thing dogs have - energy level!
        self.energy = 100
        # All dogs start with full energy (100)!
        
        """
        TEACHER: "I added one more thing! Every dog starts with 100 energy.
        We didn't need to ask for this - we just decided all dogs start 
        with full energy when they're born. It's like giving every new 
        dog a full tummy! 🍖"
        """
    
    # Step 3: Adding things dogs can DO (methods)
    def bark(self):
        # A method is a function that belongs to our class
        # This one makes the dog bark!
        
        """
        TEACHER: "Now let's teach our dogs to DO something! 
        Dogs can bark, right? Let's add that!
        
        See how we use 'def' again? We're making another function!
        This one is called 'bark' and it needs 'self' so it knows 
        WHICH dog is barking."
        """
        
        print(f"{self.name} says: WOOF WOOF! 🐕")
        # This prints the dog's name and then "WOOF WOOF!"
        # The f before the quotes makes it a "format string"
        # The {self.name} gets replaced with the actual dog's name
        
        """
        TEACHER: "This line PRINTS something to the screen!
        
        The 'f' before the quotes is special - it means we can put 
        {self.name} inside and it will show the ACTUAL dog's name!
        
        So if our dog is named Buddy, it will print:
        'Buddy says: WOOF WOOF!' 
        
        Cool, right? 😎"
        """
    
    def run(self):
        # This makes the dog run and uses energy!
        
        """
        TEACHER: "Let's add another action - running! 
        When dogs run, they use energy, so we'll subtract 10 energy."
        """
        
        if self.energy > 0:
            # Only run if the dog has energy!
            # "if" means "only do this when something is true"
            # self.energy > 0 means "if energy is greater than zero"
            
            """
            TEACHER: "This 'if' is like a guard at the door! 👮
            It says: 'Only let the dog run if it has more than 0 energy!'
            
            The > symbol means 'greater than'
            So we're checking: Is the energy bigger than 0?"
            """
            
            self.energy = self.energy - 10
            # Subtract 10 from energy
            # This is the same as self.energy -= 10
            
            """
            TEACHER: "When the dog runs, we take away 10 energy.
            
            'self.energy = self.energy - 10' means:
            Take the current energy, subtract 10, and save it back!
            
            It's like: 'I had $100, I spent $10, now I have $90'"
            """
            
            print(f"{self.name} is running! 🏃 Energy now: {self.energy}")
            # Print that the dog is running and show energy left
            
            """
            TEACHER: "Then we print a message showing the dog running 
            and how much energy it has left!"
            """
            
        else:
            # If energy is 0 or less, the dog is too tired!
            
            """
            TEACHER: "'else' means 'if that first check was NOT true'
            So if the dog has 0 or less energy, this happens instead:"
            """
            
            print(f"{self.name} is too tired to run! 😴")
            
            """
            TEACHER: "We print that the dog is too tired. 
            Poor puppy needs a nap! 💤"
            """
    
    def sleep(self):
        # This restores energy!
        
        """
        TEACHER: "Dogs get tired, so let's add a way to rest!"
        """
        
        self.energy = 100
        # Set energy back to full
        
        print(f"{self.name} took a nap! Energy restored to {self.energy}! 💤")
        
        """
        TEACHER: "When a dog sleeps, we set energy back to 100 - 
        fully charged! Like plugging in your tablet! 🔋"
        """


# ====================================================================
# PART 3: MAKING MULTIPLE DOGS - OBJECTS (35-55 minutes)
# ====================================================================

"""
TEACHER SCRIPT:
--------------
"WOW! We just created our DOG blueprint! 🎉

But we don't have any ACTUAL dogs yet. The blueprint just tells us 
HOW to make dogs.

Now let's use our blueprint to create REAL dogs! This is the fun part!"
"""

# Creating our first dog!
print("\n" + "="*50)
print("🐕 WELCOME TO THE MAGICAL PET SHOP! 🐕")
print("="*50 + "\n")

"""
TEACHER: "These print statements just make our program look nice.
The \n makes a new line (moves down)
The = symbols make a pretty border
Let's create our first dog!"
"""

# Dog #1: Buddy
buddy = Dog("Buddy", "brown")
# This line CREATES a dog using our blueprint!
# We call it "buddy" (with lowercase b)
# We give it the name "Buddy" and color "brown"

"""
TEACHER: "This is THE MAGIC MOMENT! ✨

'buddy = Dog("Buddy", "brown")'

Let me break this down super carefully:

1. 'Dog' - We're using our blueprint!
2. The parentheses () mean we're CREATING one!
3. "Buddy" - This is the name we're giving (goes to the 'name' parameter)
4. "brown" - This is the color (goes to the 'color' parameter)
5. 'buddy =' means we're calling this dog 'buddy' in our code

So now we have a REAL dog named Buddy who is brown!

The __init__ function ran automatically and set everything up!"

[PAUSE FOR QUESTIONS - This is a key concept!]
"""

# Let's see what Buddy can do!
print("Meet our first dog:")
print(f"Name: {buddy.name}")
print(f"Color: {buddy.color}")
print(f"Energy: {buddy.energy}")
print()

"""
TEACHER: "Now we can ACCESS Buddy's information!

'buddy.name' means 'Buddy's name'
'buddy.color' means 'Buddy's color'
'buddy.energy' means 'Buddy's energy'

The dot . is like an arrow pointing to something that belongs to buddy!

What do you think it will print? Let's run it and see!"
"""

# Make Buddy do things!
buddy.bark()
# This makes Buddy bark!
# We use the dot . and then the action name

"""
TEACHER: "Now watch - we can make Buddy DO things!

'buddy.bark()' means 'Hey Buddy, bark!'

The () at the end means 'do this action now!'

Let's see what happens!"
"""

buddy.run()
buddy.run()
buddy.bark()

"""
TEACHER: "Let's make Buddy run TWICE and bark again!
Watch the energy go down each time he runs!"

[RUN THE CODE and point out how energy decreases]
"""

print(f"\nBuddy's energy is now: {buddy.energy}")

"""
TEACHER: "See? Buddy started with 100 energy. 
He ran twice (that's 20 energy used), so now he has 80!"
"""

# Creating MORE dogs!
print("\n" + "-"*50)
print("Let's add more dogs to our pet shop!")
print("-"*50 + "\n")

"""
TEACHER: "Here's what's REALLY cool about classes:
We can use the SAME blueprint to make as many dogs as we want!
Each one will be different!"
"""

# Dog #2: Luna
luna = Dog("Luna", "white")

"""
TEACHER: "Same exact code pattern, but with a different name and color!
Now we have a second dog named Luna who is white!"
"""

# Dog #3: Max
max_dog = Dog("Max", "black")

"""
TEACHER: "And a third! Notice I called this one 'max_dog' because 
'max' is a built-in Python function, so it's better to be specific.
But the dog's NAME is still 'Max'!"
"""

# Show all our dogs
print("🎉 Our pet shop now has 3 dogs! 🎉\n")

luna.bark()
max_dog.bark()
buddy.bark()

"""
TEACHER: "Let's make all three bark! Each one will say their OWN name!
That's because each dog REMEMBERS its own information!"

[RUN IT and show how each dog has its own name]

"See?! Buddy says his name, Luna says her name, Max says his name!
They're all using the SAME bark function, but each dog knows who THEY are!"
"""

# Make them all run
print("\n🏃 Race time! 🏃")
buddy.run()
luna.run()
max_dog.run()

print("\n💤 Nap time! 💤")
buddy.sleep()
luna.sleep()
max_dog.sleep()

"""
TEACHER: "Each dog has its OWN energy level! They each track their 
own information separately. That's the power of objects!"
"""


# ====================================================================
# PART 4: ADDING CATS - SECOND CLASS (55-70 minutes)
# ====================================================================

"""
TEACHER SCRIPT:
--------------
"Okay coders, you're doing AMAZING! 🌟

Our pet shop has dogs, but what if we want cats too? 
Do we need to write ALL that code again? 

NO! We just make a NEW blueprint for cats! 
They're similar to dogs but also different. Let's see how!"
"""

class Cat:
    # A new blueprint for cats!
    
    """
    TEACHER: "See? Same pattern! We use the word 'class' again!"
    """
    
    def __init__(self, name, color):
        # Same birth certificate setup!
        self.name = name
        self.color = color
        self.energy = 100
        
        """
        TEACHER: "This looks almost the same as dogs! 
        Cats also have names, colors, and energy!"
        """
        
        self.lives = 9
        # Cats have 9 lives! (This is just for fun)
        
        """
        TEACHER: "But cats have something special - 9 lives! 😸
        We added one extra thing that dogs don't have!"
        """
    
    def meow(self):
        # Cats don't bark - they meow!
        print(f"{self.name} says: MEOW! 🐱")
        
        """
        TEACHER: "Cats don't bark - they meow! 
        So we made a different function with a different sound!"
        """
    
    def run(self):
        # Cats can run too, but they're different!
        if self.energy > 0:
            self.energy = self.energy - 15
            # Cats use MORE energy (15 instead of 10) because they're faster!
            print(f"{self.name} is running super fast! 💨 Energy: {self.energy}")
        else:
            print(f"{self.name} is too tired! 😴")
            
        """
        TEACHER: "Notice this is SIMILAR to the dog's run function, 
        but cats use 15 energy because they run faster! 
        Same action, slightly different behavior!"
        """
    
    def sleep(self):
        # Same as dogs!
        self.energy = 100
        print(f"{self.name} is napping! 😺 Energy: {self.energy}")
    
    def purr(self):
        # Cats can do something dogs can't - PURR!
        print(f"{self.name} is purring! PURRRRR~ 🎵")
        
        """
        TEACHER: "This is something ONLY cats can do! 
        Dogs don't have a purr function, and cats don't have a bark function!
        Different blueprints give us different abilities!"
        """


# Let's create some cats!
print("\n" + "="*50)
print("🐱 ADDING CATS TO OUR PET SHOP! 🐱")
print("="*50 + "\n")

"""
TEACHER: "Now let's make some cats using our Cat blueprint!"
"""

# Cat #1: Whiskers
whiskers = Cat("Whiskers", "orange")

"""
TEACHER: "Same pattern! But this time we use the Cat blueprint, 
not the Dog blueprint!"
"""

# Cat #2: Shadow
shadow = Cat("Shadow", "black")

# Show what cats can do
print("Meet our cats:\n")
whiskers.meow()
shadow.meow()

"""
TEACHER: "Our cats can meow!"
"""

print()
whiskers.purr()
shadow.purr()

"""
TEACHER: "And they can purr - something dogs can't do!"
"""

print("\n🏃 Let's see cats run! 🏃")
whiskers.run()
shadow.run()

"""
TEACHER: "Cats use 15 energy when running, remember? 
They're faster than dogs!"
"""

print(f"\n✨ Whiskers has {whiskers.lives} lives!")
print(f"✨ Shadow has {shadow.lives} lives!")

"""
TEACHER: "And cats have 9 lives - something dogs don't have at all!"
"""


# ====================================================================
# PART 5: FUN CHALLENGE TIME (70-85 minutes)
# ====================================================================

"""
TEACHER SCRIPT:
--------------
"Alright superstars! You've learned SO MUCH! Let's do a fun challenge!

I want YOU to help me create ONE more pet. Let's make a BIRD! 🐦

What should birds have?
[Let kids suggest: name, color, energy]

What should birds be able to DO?
[Let kids suggest: fly, chirp, eat]

Let's code it TOGETHER!"

[Guide them through creating the Bird class. Let them tell you what to type.
Make mistakes on purpose and let them catch them! This builds confidence.]
"""

# Challenge: Create a Bird class (do this together with students)
class Bird:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.energy = 100
        self.can_fly = True  # Birds can fly!
    
    def chirp(self):
        print(f"{self.name} says: CHIRP CHIRP! 🐦")
    
    def fly(self):
        if self.energy > 0:
            self.energy = self.energy - 20  # Flying uses lots of energy!
            print(f"{self.name} is flying high! 🦅 Energy: {self.energy}")
        else:
            print(f"{self.name} is too tired to fly! Needs rest! 😴")
    
    def eat(self):
        # Eating gives energy!
        self.energy = self.energy + 30
        if self.energy > 100:
            self.energy = 100  # Can't go over 100!
        print(f"{self.name} ate some seeds! 🌾 Energy: {self.energy}")
    
    def sleep(self):
        self.energy = 100
        print(f"{self.name} is sleeping! 😴")

# Create birds!
print("\n" + "="*50)
print("🐦 ADDING BIRDS TO OUR PET SHOP! 🐦")
print("="*50 + "\n")

tweety = Bird("Tweety", "yellow")
robin = Bird("Robin", "red")

tweety.chirp()
robin.chirp()

print()
tweety.fly()
robin.fly()

print()
tweety.eat()
robin.eat()

"""
TEACHER: "Look what we built together! 🎉
Now our pet shop has dogs, cats, AND birds!
Each type of pet has its own blueprint (class),
and we can make as many of each as we want!"
"""


# ====================================================================
# PART 6: CELEBRATION & REVIEW (85-90 minutes)
# ====================================================================

"""
TEACHER SCRIPT:
--------------
"WOW! Look at what you've created! Let's have a pet show! 🎪"
"""

print("\n" + "="*50)
print("🎪 THE GREAT PET SHOW! 🎪")
print("="*50 + "\n")

# Final showcase - all pets together!
print("🐕 DOGS:")
buddy.bark()
luna.bark()
max_dog.bark()

print("\n🐱 CATS:")
whiskers.meow()
whiskers.purr()
shadow.meow()
shadow.purr()

print("\n🐦 BIRDS:")
tweety.chirp()
tweety.fly()
robin.chirp()
robin.fly()

print("\n" + "="*50)
print("🌟 YOU DID IT! 🌟")
print("="*50)

"""
TEACHER SCRIPT - FINAL REVIEW:
------------------------------
"Let's remember what we learned today! 🎓

1️⃣ A CLASS is like a BLUEPRINT or RECIPE
   - It describes what something should have and what it can do
   - We made three classes: Dog, Cat, and Bird

2️⃣ An OBJECT is a REAL thing made from that blueprint
   - Buddy, Luna, and Max are dog OBJECTS
   - Whiskers and Shadow are cat OBJECTS
   - Tweety and Robin are bird OBJECTS

3️⃣ Each object remembers its OWN information
   - Buddy knows HIS name, HIS color, HIS energy
   - Luna knows HER name, HER color, HER energy
   - They're separate even though they use the same blueprint!

4️⃣ We can give objects different ABILITIES (methods)
   - Dogs can bark and run
   - Cats can meow, purr, and run
   - Birds can chirp, fly, and eat

This is called OBJECT-ORIENTED PROGRAMMING!
It's a way to organize code so it's neat and easy to understand!

You can use this for SO many things:
- Making video games (each character is an object!)
- Building apps (each button, each screen is an object!)
- Creating simulations (each car, each person is an object!)

QUESTIONS? COMMENTS? What was your favorite part? 

[Take questions and let kids share]

HOMEWORK (Optional):
Can you think of another pet to add? Maybe a Fish? A Hamster? A Dragon?!
Try creating a new class at home and show me next time! 🚀

Great job today, coders! Give yourselves a round of applause! 👏"
"""


# ====================================================================
# TEACHER NOTES:
# ====================================================================

"""
KEY TEACHING TIPS:
-----------------
1. USE PHYSICAL PROPS: 
   - Have actual toy dogs/cats or pictures
   - Show a real recipe card as "blueprint"
   - Use name tags to demonstrate self.name

2. PAUSE FREQUENTLY:
   - After each new concept, ask "Does that make sense?"
   - Have kids explain back to you in their words
   - Check for confused faces!

3. CELEBRATE MISTAKES:
   - If code doesn't work, say "Ooh, a puzzle! Let's solve it!"
   - Let kids spot errors - builds confidence
   - Share your own "mistakes" - show it's normal

4. ADJUST PACE:
   - If kids are bored, speed up
   - If confused, slow down and use more examples
   - Some kids will get it fast - have extension challenges ready

5. MAKE IT INTERACTIVE:
   - "What should we name this dog?"
   - "How much energy should running cost?"
   - "What sound does a cat make?"
   - Let THEM make decisions!

6. CONNECT TO THEIR LIVES:
   - "Just like you have a name and can run, our dogs do too!"
   - "Classes are like cookie cutters - same shape, different cookies!"
   - "Objects are like you and your friends - you're all humans (same class)
      but you have different names and favorite colors!"

COMMON STRUGGLES TO WATCH FOR:
-----------------------------
- Confusing class name (Dog) with object name (buddy)
  → Solution: "Dog is the blueprint, buddy is the actual dog"

- Forgetting self
  → Solution: "self means THIS one - the one we're talking about right now"

- Not understanding the dot notation
  → Solution: "The dot is an arrow - buddy.name means buddy's name"

- Why __init__ is special
  → Solution: "It's the robot that builds new objects automatically"

EXTENSION IDEAS FOR FAST LEARNERS:
---------------------------------
- Add a "hunger" attribute that decreases when running
- Create a "feed" method to restore hunger
- Make pets interact with each other
- Add a PetStore class that holds all the pets
- Create a simple game where you care for pets

Remember: The goal is to make them EXCITED about coding, not to make 
them experts in one day. If they leave saying "That was fun!" you've 
succeeded! 🌟
"""