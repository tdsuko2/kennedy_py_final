from tkinter import Tk, Canvas, HIDDEN, NORMAL
root = Tk()
root.title("screen pet")

def toggle_eyes():
    current_color = c.itemcget(eye_left, "fill")
    new_color = c.body_color if current_color == 'white' else 'white'
    current_state = c.itemcget(pupil_left, 'state')
    new_state = NORMAL if current_state == HIDDEN else HIDDEN
    c.itemconfigure(pupil_left, state= new_state)
    c.itemconfigure(pupil_right, state= new_state)
    c.itemconfigure(eye_left, fill=new_color)
    c.itemconfigure(eye_right, fill=new_color)
    
def show_happy(event):
    if(20 <= event.x <= 350) and (20 <= event.y <= 350):
        c.itemconfigure(mouth_happy, state = NORMAL)
        c.itemconfigure(mouth_sad, state = HIDDEN)
        c.happy_face = 1
        
    return
    
def hide_happy(event):
    c.itemconfigure(mouth_happy, state= HIDDEN)
    c.itemconfigure(mouth_sad, state= NORMAL)
    return

def sad():
    if c.happy_face == 0:
        c.itemconfigure(mouth_happy, state = HIDDEN)
        c.itemconfigure(mouth_sad, state = NORMAL)
    else:
        c.happy_face -= 1
    root.after(4000, sad)
    
root.after(1000, sad)

    
    
def blink():
    toggle_eyes()
    root.after(200, toggle_eyes)
    root.after(3000, blink)
    
root.after(1000, blink)
    
def toggle_bow():
    if not c.toggle_bow:
        c.itemconfigure(bow_lefts, state = NORMAL)
        c.itemconfigure(bow_rights, state = NORMAL)
        c.toggle_bow = True
    else:
        c.itemconfigure(bow_lefts, state = HIDDEN)
        c.itemconfigure(bow_rights, state = HIDDEN)
        c.toggle_bow = False
        
def bow(event):
    toggle_bow()
    root.after(1000, toggle_bow)
    return

c = Canvas(root, width=400,height=400,bg ="purple", highlightthickness= 0)
c.pack()

c.body_color = "pink"

body = c.create_oval(35, 20 , 356, 354, outline= 'black', fill = c.body_color)
eye_left = c.create_oval(130, 110, 160, 170, fill="white")
eye_right = c.create_oval(230, 110, 260, 170, fill="white")
pupil_left = c.create_oval(140, 130, 150, 140, fill="black")
pupil_right = c.create_oval(240, 130, 250, 140, fill="black")
mouth_happy = c.create_line(170, 250, 200, 282, 230, 250, smooth=1,width=2, state=NORMAL)
mouth_sad = c.create_line(170, 250, 200, 232, 230, 250, smooth=1,width=2, state=HIDDEN)
bow_left = c.create_polygon(145, 325, 145, 375, 220, 350, fill='orange')
bow_right = c.create_polygon(245, 325, 245, 375, 170, 350, fill='orange')
bow_lefts = c.create_polygon(100, 325, 100, 375, 220, 350, fill='orange', state=HIDDEN)
bow_rights = c.create_polygon(300, 325, 300, 375, 170, 350, fill='orange', state=HIDDEN)
left_ear = c.create_polygon(100, 10, 70, 85, 130, 35, fill=c.body_color, state=NORMAL)
right_ear = c.create_polygon(295, 10, 260, 35, 323, 85, fill=c.body_color, state=NORMAL)
c.bind('<Motion>', show_happy)
c.bind('<Leave>', hide_happy)
c.toggle_bow = False
c.happy_face = 1
c.bind('<Double-1>', bow)
root.mainloop()