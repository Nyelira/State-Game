import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Games")
#htike eain dray linn test

screen.addshape("blank_states_img.gif")
turtle.shape("blank_states_img.gif")

data = pandas.read_csv("50_states.csv")
all_state = data.state.to_list()
guessed_state = []

while len(guessed_state) < 50:


    answer_state = screen.textinput(title=f"{len(guessed_state)}/50 States Correct", prompt="What's the state name.")

    if answer_state == "Stop":
        missing_states = []
        for state in all_state:
            if state not in guessed_state:
                missing_states.append(state)

        learn_state = pandas.DataFrame(missing_states)
        learn_state.to_csv("state_to_learn.csv")
        
        break

    if answer_state in all_state:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()

        state_data = data[data.state == answer_state]

        t.goto(state_data.x.item(), state_data.y.item())
        t.write(state_data.state.item())
    
screen.exitonclick()