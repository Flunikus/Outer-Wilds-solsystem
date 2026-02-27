import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


# -------------------------
# Setup
# -------------------------
# Konstanter
#--------------------------
G = 2.378*10**-6 #Gravitations konstant for outerwilds
G_s = 1 #Gravitations konstant skalar

dt = 1 # tidsskridt

N = 6 # Antal bodies
# Variabler
# -------------------------
m = np.array([10**14,6*10**8,2*10**9,3*10**9,1.5*10**10,5*10**10]) # masse array kg

x = np.array([0.0,0.0,0.0,0.0,0.0,0.0]) # x position array m
y = np.array([0.0, 4950.0, 8532.0, 11772.0, 16488.0, 20016.0]) # y position array m

vx = np.array([0.0,0.0,0.0,0.0,0.0,0.0,]) #x start fart m/s
vy = np.array([0.0,0.0,0.0,0.0,0.0,0.0,]) #y start fart m/s
#array med N antal 0 m/s^2
ax = np.zeros([N]) 
ay = np.zeros([N])
#orbit velocity m/s
#--------------------------
for i in range(1,N):
    r = abs(y[i])
    vx[i] += np.sqrt(G*G_s * m[0] / r)

# størrelse og farve på planeter
size = np.array([4000/2,340/2,500/2,600/2,1000/2,1500/2]) #radier i m
color = np.array(["#ffe70c","#b36a3f","#486f62","#7a6b7f","#78c9c1","#583434"]) #farver til planeter

# Figur setup
# -------------------------
fig = plt.figure()

# Fjern toolbar helt
#fig.canvas.manager.toolbar.pack_forget()

ax_plot = fig.add_axes([0, 0, 1, 1])  # fylder hele figuren

# Styling
#-------------------------
ax_plot.set_facecolor("black")
ax_plot.set_aspect("equal")
ax_plot.set_anchor("C")
ax_plot.set_xticks([])
ax_plot.set_yticks([])

#23km * 23km solsystem
ax_plot.set_xlim(-23000, 23000) 
ax_plot.set_ylim(-23000, 23000)

bodies = ax_plot.scatter(x, y, s=size, c=color) #tegner vores planeter og stjerne som scatterplot
#--------------------------
# trails
#--------------------------
# Historik til trails
# -------------------------
x_hist = [[] for _ in range(N)]
y_hist = [[] for _ in range(N)]
# trail list
#--------------------------
# trails
trail_lines = []

size_trail = np.array([size[0]*0.1,size[1]*0.1,size[2]*0.1,size[3]*0.1,size[4]*0.1,size[5]*0.1]) #størrelse på trails
color_trail = np.array(["#ffe70c","#b36a3f","#486f62","#7a6b7f","#78c9c1","#583434"]) #farver til trails

for i in range(N):
    track, = ax_plot.plot([], [], color=color_trail[i], lw=1)
    trail_lines.append(track)
# -------------------------
#update
# -------------------------
def update(frame):
    global m, x, y, vx, vy, ax, ay, x_hist, y_hist #globale variabler
    
    print("position",x[0],y[0])
    print("fart",vx[0],vy[0])
    #resetter acceleration
    ax[:] = 0  
    ay[:] = 0
    #physics engine
    #----------------------
    #Kraft størrelse
    for i in range(N):
        for j in range(N):
            if i != j:
                dx = x[j]-x[i]
                dy = y[j]-y[i]
                
                r = ((dx**2+dy**2)**0.5)+ 1e-10 #distance immellem objekter
                
                F = G_s*G*((m[i]*m[j])/r**2) #kraft størrelse mellem objekter
                
                #størrelse gange med enhedsvektor delt med acc
                ax[i] += F*dx/(m[i]*r) 
                ay[i] += F*dy/(m[i]*r)
    #fart og position med verlet metode
    ax_old = ax.copy()
    ay_old = ay.copy()
    
    vx += 0.5*(ax+ax_old) * dt
    vy += 0.5*(ay+ay_old) * dt
    x += vx * dt
    y += vy * dt
    #trail mechanics
    #-----------------------
    for i in range(N):
        # Gem historik
        x_hist[i].append(x[i])
        y_hist[i].append(y[i])
        
        if len(x_hist[1])>100:
            x_hist[1].pop(0)
            y_hist[1].pop(0)
        elif len(x_hist[i])>200:
            x_hist[i].pop(0)
            y_hist[i].pop(0)
        
        trail_lines[i].set_data(x_hist[i]+size[i], y_hist[i]) #tilføjer trail
    #tegner ny graf
    bodies.set_offsets(np.c_[x,y]) #tilføjer position til bodies
    return [bodies]+trail_lines
# -------------------------
#animatronics
# -------------------------
ani = animation.FuncAnimation(fig, update, frames=20000, interval=1, blit=False)
plt.show()