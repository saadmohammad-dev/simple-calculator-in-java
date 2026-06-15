import cv2
import mediapipe as mp
from math import hypot
import winsound
import time
import tkinter as tk
from tkinter import messagebox
import threading

# ================= LOGIN =================
USERNAME = "admin"
PASSWORD = "1234"

def login():
    if user_entry.get() == USERNAME and pass_entry.get() == PASSWORD:
        messagebox.showinfo("Login", "Login Successful")
        login_win.destroy()
        open_control_panel()
    else:
        messagebox.showerror("Login", "Invalid Username or Password")

login_win = tk.Tk()
login_win.title("AI Driver Login")
login_win.geometry("320x220")
login_win.configure(bg="#F2F6FC")
login_win.resizable(False, False)

tk.Label(login_win, text="AI Driver Login",
         bg="#F2F6FC", fg="#1F3C88",
         font=("Arial", 16, "bold")).pack(pady=15)

tk.Label(login_win, text="Username", bg="#F2F6FC").pack()
user_entry = tk.Entry(login_win)
user_entry.pack()

tk.Label(login_win, text="Password", bg="#F2F6FC").pack()
pass_entry = tk.Entry(login_win, show="*")
pass_entry.pack()

tk.Button(login_win, text="Login", width=15,
          bg="#007BFF", fg="white",
          command=login).pack(pady=15)

# ================= AI SETUP =================
mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(refine_landmarks=True)
cap = cv2.VideoCapture(0)

def dist(p1, p2):
    return hypot(p1[0]-p2[0], p1[1]-p2[1])

def eye_ratio(lm, idx, w, h):
    p = [(int(lm[i].x*w), int(lm[i].y*h)) for i in idx]
    h_d = dist(p[0], p[3])
    v_d = dist(((p[1][0]+p[2][0])//2, (p[1][1]+p[2][1])//2),
               ((p[4][0]+p[5][0])//2, (p[4][1]+p[5][1])//2))
    return h_d / v_d if v_d != 0 else 0

def mouth_ratio(lm, idx, w, h):
    p = [(int(lm[i].x*w), int(lm[i].y*h)) for i in idx]
    return dist(p[1], p[3]) / dist(p[0], p[2])

LEFT_EYE = [33,160,158,133,153,144]
RIGHT_EYE = [362,385,387,263,373,380]
MOUTH = [78,13,308,14]

# thresholds
EYE_T = 4.0      # eyes closed when ratio < 4
MOUTH_T = 0.5    # yawning when ratio > 0.5
HEAD_T = 0.35    # looking away when nose x < 0.35 or > 0.65

detect_on = False

# Alarm runs in a separate thread to avoid blocking the camera loop
alarm_running = False
alarm_lock = threading.Lock()

def alarm_worker():
    global alarm_running
    with alarm_lock:
        alarm_running = True
    end_time = time.time() + 7
    while time.time() < end_time:
        winsound.Beep(1000, 300)  # short beep
        time.sleep(0.3)           # pause to simulate vibration
    with alarm_lock:
        alarm_running = False

def trigger_alarm():
    global alarm_running
    with alarm_lock:
        if alarm_running:
            return
    threading.Thread(target=alarm_worker, daemon=True).start()

# ================= LICENSE REQUIREMENTS =================
def open_license_requirements():
    content = (
        "Driving License Requirements (General Guidance):\n\n"
        "• Minimum Age:\n"
        "  - Usually 18 years for car/motorcycle; higher for commercial/heavy vehicles.\n\n"
        "• National Identity Card (CNIC):\n"
        "  - Valid original CNIC as proof of identity/residency.\n\n"
        "• Medical Fitness Certificate:\n"
        "  - Issued by an authorized doctor; includes eyesight and general health.\n\n"
        "• Learner’s Permit:\n"
        "  - Must be held for a minimum period (e.g., ~42 days) before permanent license.\n\n"
        "• Application Form & Fee:\n"
        "  - Completed form, required documents, and payment of issuance fee.\n\n"
        "• Driving Tests:\n"
        "  - Theory test (traffic signs and rules).\n"
        "  - Practical test (vehicle handling and road safety).\n\n"
        "• Photographs:\n"
        "  - Passport-size photos as per local requirements.\n\n"
        "Note: Requirements vary by region. Check your local licensing authority for exact rules and timelines."
    )

    win = tk.Toplevel()
    win.title("Driving License Requirements")
    win.geometry("560x380")
    win.configure(bg="#F2F6FC")

    frame = tk.Frame(win, bg="#F2F6FC")
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    scrollbar = tk.Scrollbar(frame)
    scrollbar.pack(side="right", fill="y")

    text = tk.Text(frame, wrap="word", yscrollcommand=scrollbar.set,
                   font=("Arial", 12), bg="#FFFFFF")
    text.pack(fill="both", expand=True)
    text.insert("1.0", content)
    text.config(state="disabled")

    scrollbar.config(command=text.yview)

    tk.Button(win, text="Close", command=win.destroy).pack(pady=8)

# ================= VISUAL TRAFFIC SIGNS EDUCATION =================
def open_signs_education():
    # Each item: name, description, draw_function
    def draw_stop(canvas):
        canvas.delete("all")
        canvas.configure(bg="#F2F6FC")
        # Red octagon
        canvas.create_polygon(
            140,40, 210,40, 250,80, 250,150, 210,190, 140,190, 100,150, 100,80,
            fill="#dc3545", outline="black", width=2
        )
        canvas.create_text(175,115, text="STOP", fill="white", font=("Arial", 18, "bold"))

    def draw_no_entry(canvas):
        canvas.delete("all")
        canvas.configure(bg="#F2F6FC")
        # Red circle
        canvas.create_oval(100,50,250,200, fill="#dc3545", outline="black", width=2)
        # White horizontal bar
        canvas.create_rectangle(120,115,230,135, fill="white", outline="white")

    def draw_speed_limit(canvas, limit=60):
        canvas.delete("all")
        canvas.configure(bg="#F2F6FC")
        # White circle with red border
        canvas.create_oval(100,50,250,200, fill="white", outline="#dc3545", width=6)
        canvas.create_text(175,125, text=str(limit), fill="black", font=("Arial", 24, "bold"))
        canvas.create_text(175,160, text="km/h", fill="#6C757D", font=("Arial", 12, "bold"))

    def draw_pedestrian_crossing(canvas):
        canvas.delete("all")
        canvas.configure(bg="#F2F6FC")
        # Road rectangle
        canvas.create_rectangle(80,60,270,200, fill="#343a40", outline="#343a40")
        # Zebra stripes
        for i in range(8):
            x1 = 90 + i*22
            canvas.create_rectangle(x1,80, x1+16,180, fill="white", outline="white")

        # Pedestrian symbol (simple stick figure)
        canvas.create_oval(140,30,160,50, fill="#ffc107", outline="#856404")
        canvas.create_line(150,50,150,85, fill="#ffc107", width=3)
        canvas.create_line(150,60,138,70, fill="#ffc107", width=3)
        canvas.create_line(150,60,162,70, fill="#ffc107", width=3)
        canvas.create_line(150,85,138,100, fill="#ffc107", width=3)
        canvas.create_line(150,85,162,100, fill="#ffc107", width=3)

    def draw_roundabout(canvas):
        canvas.delete("all")
        canvas.configure(bg="#F2F6FC")
        # Blue circle background
        canvas.create_oval(90,40,260,210, fill="#0d6efd", outline="black", width=2)
        # White circular arrows (simplified)
        canvas.create_arc(120,70,230,180, start=30, extent=120, style="arc", outline="white", width=6)
        canvas.create_arc(120,70,230,180, start=210, extent=120, style="arc", outline="white", width=6)

    def draw_traffic_light(canvas):
        canvas.delete("all")
        canvas.configure(bg="#F2F6FC")
        # Housing
        canvas.create_rectangle(130,40,220,220, fill="#343a40", outline="black", width=2)
        # Red, Yellow, Green lights
        canvas.create_oval(145,55,205,115, fill="#dc3545", outline="black")
        canvas.create_oval(145,95,205,155, fill="#ffc107", outline="black")
        canvas.create_oval(145,135,205,195, fill="#28a745", outline="black")

    signs = [
        {"name": "Stop", "desc": "Bring your vehicle to a complete halt at the stop line and proceed only when safe.", "draw": draw_stop},
        {"name": "No Entry", "desc": "Road closed to traffic from your direction.", "draw": draw_no_entry},
        {"name": "Speed Limit 60", "desc": "Maximum permitted speed is 60 km/h under ideal conditions.", "draw": lambda c: draw_speed_limit(c, 60)},
        {"name": "Pedestrian Crossing", "desc": "Be prepared to stop; pedestrians may be crossing ahead.", "draw": draw_pedestrian_crossing},
        {"name": "Roundabout Ahead", "desc": "Slow down and yield to traffic in the roundabout. Enter only when clear.", "draw": draw_roundabout},
        {"name": "Traffic Light", "desc": "Obey signal colors: Red=Stop, Yellow=Prepare, Green=Go.", "draw": draw_traffic_light},
    ]
    idx = 0

    win = tk.Toplevel()
    win.title("Traffic Signs Education (Visual)")
    win.geometry("560x480")
    win.configure(bg="#F2F6FC")

    title = tk.Label(win, text="", bg="#F2F6FC",
                     fg="#1F3C88", font=("Arial", 16, "bold"))
    title.pack(pady=8)

    canvas = tk.Canvas(win, width=360, height=260, bg="#F2F6FC", highlightthickness=0)
    canvas.pack(pady=6)

    desc = tk.Label(win, text="", wraplength=520,
                    bg="#F2F6FC", font=("Arial", 12))
    desc.pack(pady=6)

    def render():
        title.config(text=signs[idx]['name'])
        signs[idx]["draw"](canvas)
        desc.config(text=signs[idx]["desc"])

    def next_item():
        nonlocal idx
        idx = (idx + 1) % len(signs)
        render()

    def prev_item():
        nonlocal idx
        idx = (idx - 1) % len(signs)
        render()

    controls = tk.Frame(win, bg="#F2F6FC")
    controls.pack(pady=8)
    tk.Button(controls, text="Previous", width=12, command=prev_item).grid(row=0, column=0, padx=6)
    tk.Button(controls, text="Next", width=12, command=next_item).grid(row=0, column=1, padx=6)
    tk.Button(controls, text="Close", width=12, command=win.destroy).grid(row=0, column=2, padx=6)

    render()

# ================= TRAFFIC RULES & SAFETY TIPS =================
def open_rules_tips():
    text_content = (
        "Essential Traffic Rules & Safety Tips:\n\n"
        "• Always wear seatbelts; ensure passengers do as well.\n"
        "• Respect posted speed limits; adjust for weather and traffic.\n"
        "• Keep safe following distance (3-second rule minimum).\n"
        "• Avoid phone use while driving; use hands-free if necessary.\n"
        "• Use indicators early when turning or changing lanes.\n"
        "• Do not overtake on solid lines or near intersections.\n"
        "• Yield to pedestrians; be extra cautious in school zones.\n"
        "• Stop fully at stop signs; look left-right-left before proceeding.\n"
        "• Maintain vehicle: brakes, tires, lights, mirrors.\n"
        "• Rest well before long trips; take breaks every 2 hours.\n"
        "• Keep an emergency kit: water, first aid, flashlight, triangle.\n"
        "• In rain or fog: slow down, increase distance, use low-beams.\n"
    )
    win = tk.Toplevel()
    win.title("Traffic Rules & Safety Tips")
    win.geometry("560x380")
    win.configure(bg="#F2F6FC")

    frame = tk.Frame(win, bg="#F2F6FC")
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    scrollbar = tk.Scrollbar(frame)
    scrollbar.pack(side="right", fill="y")

    text = tk.Text(frame, wrap="word", yscrollcommand=scrollbar.set,
                   font=("Arial", 12), bg="#FFFFFF")
    text.pack(fill="both", expand=True)
    text.insert("1.0", text_content)
    text.config(state="disabled")

    scrollbar.config(command=text.yview)
    tk.Button(win, text="Close", command=win.destroy).pack(pady=8)

# ================= SIGNS QUIZ =================
def open_signs_quiz():
    questions = [
        ("Which sign means vehicles must stop?", ["Yield", "Stop", "No Entry"], 1),
        ("What does a No Entry sign indicate?", ["Road closed from your side", "U-turn allowed", "Parking ahead"], 0),
        ("Speed Limit 60 means?", ["Minimum speed 60", "Maximum speed 60", "Average speed 60"], 1),
        ("Pedestrian Crossing sign tells you to:", ["Speed up", "Be ready to stop", "Turn left"], 1),
        ("Roundabout ahead means:", ["Dead end", "Circular intersection", "No vehicles"], 1),
    ]
    q = 0
    score = 0

    win = tk.Toplevel()
    win.title("Traffic Signs Quiz")
    win.geometry("500x320")
    win.configure(bg="#F2F6FC")

    question = tk.Label(win, text="", wraplength=460,
                        bg="#F2F6FC", font=("Arial", 12))
    question.pack(pady=16)

    feedback = tk.Label(win, text="", bg="#F2F6FC", font=("Arial", 11))
    feedback.pack()

    def load():
        question.config(text=questions[q][0])
        for i in range(3):
            buttons[i].config(text=questions[q][1][i])

    def check(choice):
        nonlocal q, score
        correct = questions[q][2]
        if choice == correct:
            score += 1
            feedback.config(text="Correct ✅", fg="green")
        else:
            feedback.config(text=f"Wrong ❌ | Correct: {questions[q][1][correct]}",
                            fg="red")
        q += 1
        if q < len(questions):
            win.after(900, load)
        else:
            win.after(900, show_result)

    def show_result():
        for b in buttons:
            b.config(state="disabled")
        result = tk.Label(win, text=f"Score: {score}/{len(questions)}",
                          bg="#F2F6FC", fg="#1F3C88", font=("Arial", 14, "bold"))
        result.pack(pady=12)
        tk.Button(win, text="Close", command=win.destroy).pack(pady=6)

    buttons = []
    for i in range(3):
        b = tk.Button(win, width=30, command=lambda i=i: check(i))
        b.pack(pady=6)
        buttons.append(b)

    load()

# ================= HEALTH & ABOUT =================
def open_health_tips():
    content = (
        "Driver Health & Wellness Tips:\n\n"
        "• Sleep 7–8 hours before long trips; avoid driving if drowsy.\n"
        "• Hydrate and take short breaks every 2 hours to stretch.\n"
        "• Eat light; heavy meals may increase sleepiness.\n"
        "• Maintain good posture; adjust seat and mirrors comfortably.\n"
        "• Keep cabin temperature comfortable; too warm can cause drowsiness.\n"
        "• If you feel sleepy, stop safely and rest — do not push through.\n"
        "• Manage stress; calming music and deep breathing help.\n"
        "• If using medication, check labels for drowsiness warnings.\n"
    )
    win = tk.Toplevel()
    win.title("Driver Health & Wellness")
    win.geometry("560x360")
    win.configure(bg="#F2F6FC")

    frame = tk.Frame(win, bg="#F2F6FC")
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    scrollbar = tk.Scrollbar(frame)
    scrollbar.pack(side="right", fill="y")

    text = tk.Text(frame, wrap="word", yscrollcommand=scrollbar.set,
                   font=("Arial", 12), bg="#FFFFFF")
    text.pack(fill="both", expand=True)
    text.insert("1.0", content)
    text.config(state="disabled")

    scrollbar.config(command=text.yview)
    tk.Button(win, text="Close", command=win.destroy).pack(pady=8)

def open_about():
    win = tk.Toplevel()
    win.title("About")
    win.geometry("500x260")
    win.configure(bg="#F2F6FC")

    info = (
        "AI Driver Safety System\n\n"
        "Features:\n"
        "• Real-time drowsiness detection (eyes closed, head orientation, yawning).\n"
        "• 7-second alarm with simulated vibration.\n"
        "• Educational modules: visual traffic signs, rules, health tips.\n"
        "• Interactive signs quiz for practice.\n\n"
        "Purpose:\n"
        "Enhance driver awareness and safety through practical AI and education.\n"
    )
    tk.Label(win, text=info, bg="#F2F6FC",
             fg="#1F3C88", font=("Arial", 12), justify="left",
             wraplength=460).pack(padx=12, pady=16)
    tk.Button(win, text="Close", command=win.destroy).pack(pady=6)

# ================= CONTROL PANEL =================
def open_control_panel():
    global detect_on

    def start():
        global detect_on
        if not detect_on:
            detect_on = True
            status.config(text="Detection: ON", fg="green")
            threading.Thread(target=run_detection, daemon=True).start()

    def stop():
        global detect_on
        detect_on = False
        status.config(text="Detection: OFF", fg="red")

    def run_detection():
        # Individual timers for each condition (3-second continuous)
        eye_start = None
        mouth_start = None
        head_start = None
        show_until = 0

        while detect_on:
            ret, frame = cap.read()
            if not ret:
                continue

            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb)

            if results.multi_face_landmarks:
                face = results.multi_face_landmarks[0]
                eye = (eye_ratio(face.landmark, LEFT_EYE, w, h) +
                       eye_ratio(face.landmark, RIGHT_EYE, w, h)) / 2
                mouth = mouth_ratio(face.landmark, MOUTH, w, h)

                # Conditions
                eye_closed = eye < EYE_T
                yawning = mouth > MOUTH_T
                nose_x = face.landmark[1].x
                looking_away = (nose_x < HEAD_T) or (nose_x > (1 - HEAD_T))

                # Eyes closed detection (>= 3 seconds)
                if eye_closed:
                    if eye_start is None:
                        eye_start = time.time()
                    elif time.time() - eye_start >= 3:
                        cv2.putText(frame, "DROWSINESS DETECTED", (30, 60),
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                        trigger_alarm()
                        show_until = time.time() + 3
                else:
                    eye_start = None

                # Looking away detection (>= 3 seconds)
                if looking_away:
                    if head_start is None:
                        head_start = time.time()
                    elif time.time() - head_start >= 3:
                        cv2.putText(frame, "NOT LOOKING STRAIGHT", (30, 100),
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                        trigger_alarm()
                        show_until = time.time() + 3
                else:
                    head_start = None

                # Yawning detection (mouth open >= 3 seconds)
                if yawning:
                    if mouth_start is None:
                        mouth_start = time.time()
                    elif time.time() - mouth_start >= 3:
                        cv2.putText(frame, "YAWN DETECTED", (30, 140),
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                        trigger_alarm()
                        show_until = time.time() + 3
                else:
                    mouth_start = None

            # Show alert banner briefly
            if time.time() < show_until:
                cv2.putText(frame, "ALERT!", (30, 180),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

            cv2.imshow("Drowsiness Detection", frame)
            if cv2.waitKey(1) == 27:  # ESC closes camera window
                break

        cv2.destroyAllWindows()

    panel = tk.Tk()
    panel.title("AI Driver Safety System")
    panel.geometry("560x600")
    panel.configure(bg="#F2F6FC")
    panel.resizable(False, False)

    tk.Label(panel, text="Driver Safety Control",
             bg="#F2F6FC", fg="#1F3C88",
             font=("Arial", 16, "bold")).pack(pady=15)

    # Detection controls
    tk.Button(panel, text="START DETECTION",
              width=24, height=2,
              bg="#28A745", fg="white",
              command=start).pack(pady=6)

    tk.Button(panel, text="STOP DETECTION",
              width=24, height=2,
              bg="#DC3545", fg="white",
              command=stop).pack(pady=6)

    global status
    status = tk.Label(panel, text="Detection: OFF",
                      bg="#F2F6FC", fg="red",
                      font=("Arial", 12, "bold"))
    status.pack(pady=8)

    # Functional modules
    tk.Label(panel, text="Learning & Tools",
             bg="#F2F6FC", fg="#1F3C88",
             font=("Arial", 14, "bold")).pack(pady=10)

    tk.Button(panel, text="Driving License Requirements",
              width=24, height=2,
              bg="#007BFF", fg="white",
              command=open_license_requirements).pack(pady=6)

    tk.Button(panel, text="Traffic Signs Education (Visual)",
              width=24, height=2,
              bg="#0069D9", fg="white",
              command=open_signs_education).pack(pady=6)

    tk.Button(panel, text="Traffic Rules & Safety Tips",
              width=24, height=2,
              bg="#17A2B8", fg="white",
              command=open_rules_tips).pack(pady=6)

    tk.Button(panel, text="Traffic Signs Quiz",
              width=24, height=2,
              bg="#6610f2", fg="white",
              command=open_signs_quiz).pack(pady=6)

    tk.Button(panel, text="Driver Health & Wellness",
              width=24, height=2,
              bg="#20C997", fg="white",
              command=open_health_tips).pack(pady=6)

    tk.Button(panel, text="About / Project Info",
              width=24, height=2,
              bg="#6C757D", fg="white",
              command=open_about).pack(pady=10)

    tk.Label(panel, text="Press ESC in camera view to close detection window.",
             bg="#F2F6FC", fg="#6C757D",
             font=("Arial", 10)).pack(pady=6)

    panel.mainloop()

login_win.mainloop()