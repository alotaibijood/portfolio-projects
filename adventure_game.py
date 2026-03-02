import time
import random
items = []


def print_sleep(message):
    print(message)
    time.sleep(2.5)


def intro():
    print_sleep('\nYou are a cat living in the alleyway of a small town. You '
                'wake up and stretch your back in preparation '
                'for the demands of the day.')
    print_sleep('As you make your way out of the alley, you spot a grocery '
                'store to your right and a park to your left.')


def game(items):
    items = []
    food = random.choice(['seafood', 'meat', 'poultry'])
    bird = random.choice(['bluejay', 'robin', 'finch', 'sparrow'])
    intro()
    destination = validate('1', '2', 'Enter 1 to head to the grocery store, '
                           'or 2 to head to the park.')
    if destination == '1':
        grocery_intro(food)
        grocery(items, food)
    elif destination == '2':
        print_sleep('You cross the street to reach the park. You can hear '
                    'birds twittering on the branches above. Children squeal '
                    'gleefully as they chase each other around.')
        park(items, bird)


def play_again(items):
    print_sleep('Success! You got your meal for the day!')
    while True:
        answer = validate('y', 'n', 'Would you like to play '
                          'again? (y/n)').lower()
        if answer == 'y':
            print_sleep('Restarting game... \n\n')
            game(items)
        elif answer == 'n':
            print_sleep('Thanks for playing!')
            exit()


def validate(choice1, choice2, prompt):
    print_sleep('What would you like to do?')
    while True:
        choice = input(prompt + '\n').lower()
        if choice1 == choice:
            return choice
        elif choice2 == choice:
            return choice
        else:
            print_sleep(f'Please enter either {choice1} or {choice2}')


def grocery_intro(food):
    print_sleep('You walk over to the grocery store. The doors '
                'sense your presence and open, almost as if they '
                'were waiting for you.')
    print_sleep('You catch a whiff of something delicious. Following '
                'the scent, you find yourself in the butcher section.')
    print_sleep(f'Your mouth waters at the sight of {food} laid out '
                'neatly in front of you. ')
    print_sleep('You firmly decide that you MUST have some.')
    print_sleep('A man behind the counter gives you a warning look. He '
                f'must be guarding the {food}.')
    print_sleep('You look back innocently, pretending not to understand. '
                'He doesn\'t seem to buy it.')


def grocery(items, food):
    decision_grocery = validate('1', '2', 'Enter 1 to approach the collection '
                                f'of {food}, or 2 to browse the rest '
                                'of the store.')
    if decision_grocery == '1':
        approach_food(items, food)
    elif decision_grocery == '2':
        find_dollar(items, food)


def approach_food(items, food):
    if 'dollar' in items:
        print_sleep('You hop onto the counter, green paper in '
                    'mouth, which seems to please the '
                    f'{food} guardian. ')
        print_sleep('He offers you a rather small piece, and '
                    'you watch him with wide, expectant eyes. ')
        print_sleep('He sighs, as if hearing your thoughts, '
                    'and hands you a bigger piece. You happily '
                    'accept his offering. He smiles warmly.')
        items.append('food')
    else:
        print_sleep('You wait for the man to turn away then hop onto '
                    f'the {food} counter. Just as you were about to grab '
                    'a piece, the man hurriedly shoos you away. You '
                    'reluctantly return to the floor.')
        grocery(items, food)
    if 'food' in items:
        play_again(items)


def find_dollar(items, food):
    print_sleep('You stroll through the other aisles. Nothing '
                'holds your attention for long..')
    if 'dollar' in items:
        print_sleep('There\'s nothing left to do here.')
    else:
        print_sleep('..until you spot what looks like a green piece '
                    'of paper underneath one of the shelves.')
        pickup_dollar = validate('y', 'n', 'Pick up the piece '
                                 'of paper? (y/n)')
        if pickup_dollar == 'y':
            print_sleep('You carry the piece of paper in your mouth.')
            items.append('dollar')
        elif pickup_dollar == 'n':
            print_sleep('The piece of paper lies abandoned on the ground.')
    grocery(items, food)


def park(items, bird):
    decision_park = validate('1', '2', 'Enter 1 to climb the tree, or 2 to '
                             'explore the park.')
    if decision_park == '1':
        climb(items, bird)
    elif decision_park == '2':
        explore(items, bird)


def climb(items, bird):
    if 'fear_of_climbing' in items:
        print_sleep('You think you\'ve climbed enough trees for today.')
        park(items, bird)
    else:
        print_sleep('You flex your claws before leaping onto the trunk. '
                    'Skillfully, you make your way up the tree and reach '
                    'the nearest branch. ')
        print_sleep(f'Your eyes fixate on a {bird} a short '
                    'distance ahead. You ready your hind '
                    'legs to pounce, then make the jump.')
        print_sleep('Just as your paws press against the wood '
                    'beneath you, it gives way and you find yourself '
                    'plummeting towards the ground.')
        print_sleep('Luckily, the soft grass broke your fall, leaving '
                    'you relatively unharmed. What a fright!')
        print_sleep('Once the shock wore off, you lifted your gaze '
                    f'to look for the {bird} just to find that it '
                    'has already flown far, far away. Time to look '
                    'for another bird.')
        items.append('fear_of_climbing')
        park(items, bird)


def explore(items, bird):
    print_sleep('You weave between the legs of nearby children, '
                'flattening your ears at the sound of their shouts.')
    print_sleep('You notice one particular child sitting on a bench and '
                'throwing seeds on the ground, causing birds to '
                'cluster around the food.')
    print_sleep('Soon enough, the food has run out and the '
                'birds scattered. Upon seeing the birds leave, '
                'the child gets up, leaving behind a bag of '
                'birdseed. You can feel an idea forming..')
    pickup_bag = validate('y', 'n', 'Will you pick up the bag '
                          'of birdseed? (y/n)')
    if pickup_bag == 'y':
        print_sleep('You picked up the bag of birdseed.')
        items.append('birdseed')
        print_sleep('Bag in mouth, you hop off the bench and let '
                    'the seeds spill onto the ground, then crouched '
                    'underneath the bench.')
        print_sleep(f'Soon enough, an oblivious {bird} fluttered onto '
                    'the ground in front of you. You wait until it turns '
                    'around, then leap to catch it.')
        print_sleep(f'A second later, the {bird} lay limply between '
                    'your jaws.')
        items.append('food')
        play_again(items)
    elif pickup_bag == 'n':
        print_sleep('You ignore the birdseed for now.')
        park(items, bird)


game(items)
