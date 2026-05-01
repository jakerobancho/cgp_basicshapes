import tkinter as tk

root = tk.Tk()
root.title("My Runner Game")
root.geometry("800x400") 

canvas = tk.Canvas(root, width=2000, height=1000, bg="#87CEEB")
canvas.pack(fill="both", expand=True)

canvas.create_line(720, 80, 640, 40, fill="#FFD700", width=3)
canvas.create_line(720, 80, 650, 120, fill="#FFD700", width=3)
canvas.create_line(720, 80, 720, 160, fill="#FFD700", width=3)
canvas.create_line(720, 80, 790, 140, fill="#FFD700", width=3)
canvas.create_line(720, 80, 800, 80, fill="#FFD700", width=3)
canvas.create_oval(680, 40, 760, 120, fill="#FFD700", outline="#FFA500", width=2)

canvas.create_polygon(0, 350, 150, 200, 300, 350, fill="#708090", outline="#708090")
canvas.create_polygon(150, 200, 110, 240, 190, 240, fill="white", outline="white")

canvas.create_polygon(200, 350, 400, 150, 600, 350, fill="#778899", outline="#778899")
canvas.create_polygon(400, 150, 350, 200, 450, 200, fill="white", outline="white")

canvas.create_polygon(500, 350, 650, 230, 800, 350, fill="#708090", outline="#708090")
canvas.create_polygon(650, 230, 610, 260, 690, 260, fill="white", outline="white")

canvas.create_oval(150, 80, 200, 110, fill="white", outline="white")
canvas.create_oval(180, 70, 240, 100, fill="white", outline="white")
canvas.create_oval(190, 90, 250, 115, fill="white", outline="white")

canvas.create_oval(550, 100, 600, 125, fill="white", outline="white")
canvas.create_oval(580, 95, 630, 120, fill="white", outline="white")
canvas.create_oval(610, 105, 650, 130, fill="white", outline="white")

canvas.create_arc(300, 50, 330, 70, start=0, extent=180, style=tk.ARC, outline="#4682B4", width=2)
canvas.create_arc(330, 50, 360, 70, start=0, extent=180, style=tk.ARC, outline="#4682B4", width=2)
canvas.create_arc(100, 120, 120, 135, start=0, extent=180, style=tk.ARC, outline="#4682B4", width=2)
canvas.create_arc(120, 120, 140, 135, start=0, extent=180, style=tk.ARC, outline="#4682B4", width=2)

canvas.create_rectangle(0, 350, 2000, 1000, fill="#8B4513", outline="#8B4513")
canvas.create_rectangle(0, 350, 2000, 365, fill="#228B22", outline="#006400", width=2)

canvas.create_line(20, 350, 25, 340, 30, 350, fill="#006400", width=2)
canvas.create_line(150, 350, 155, 335, 160, 350, fill="#006400", width=2)
canvas.create_line(400, 350, 405, 340, 410, 350, fill="#006400", width=2)
canvas.create_line(700, 350, 705, 335, 710, 350, fill="#006400", width=2)

canvas.create_rectangle(100, 390, 130, 400, fill="#654321", outline="#654321")
canvas.create_rectangle(300, 420, 350, 425, fill="#654321", outline="#654321")
canvas.create_rectangle(600, 380, 615, 395, fill="#654321", outline="#654321")
canvas.create_rectangle(700, 410, 740, 415, fill="#654321", outline="#654321")

canvas.create_rectangle(610, 290, 630, 350, fill="#2E8B57", outline="#006400", width=2)
canvas.create_rectangle(590, 310, 610, 325, fill="#2E8B57", outline="#006400", width=2)
canvas.create_rectangle(590, 300, 605, 310, fill="#2E8B57", outline="#006400", width=2)
canvas.create_rectangle(630, 300, 650, 315, fill="#2E8B57", outline="#006400", width=2)
canvas.create_rectangle(635, 290, 650, 300, fill="#2E8B57", outline="#006400", width=2)

canvas.create_line(610, 300, 605, 300, fill="#006400", width=2)
canvas.create_line(630, 310, 635, 310, fill="#006400", width=2)
canvas.create_line(620, 290, 620, 285, fill="#006400", width=2)

canvas.create_rectangle(65, 340, 75, 355, fill="#90EE90", outline="#2E8B57", width=2)
canvas.create_rectangle(85, 340, 95, 355, fill="#90EE90", outline="#2E8B57", width=2)

canvas.create_oval(50, 290, 110, 345, fill="#98FB98", outline="#2E8B57", width=2)
canvas.create_polygon(50, 310, 35, 320, 50, 330, fill="#98FB98", outline="#2E8B57", width=2)

canvas.create_oval(70, 305, 80, 325, fill="black")
canvas.create_oval(90, 305, 100, 325, fill="black")
canvas.create_oval(72, 308, 76, 314, fill="white", outline="white")
canvas.create_oval(92, 308, 96, 314, fill="white", outline="white")

canvas.create_oval(60, 322, 70, 328, fill="#FFB6C1", outline="#FFB6C1")
canvas.create_oval(100, 322, 110, 328, fill="#FFB6C1", outline="#FFB6C1")

canvas.create_arc(75, 320, 95, 332, start=180, extent=180, style=tk.ARC, outline="black", width=2)

root.mainloop()