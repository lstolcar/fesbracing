import numpy as np
import math as mt
import matplotlib.pyplot as plt

def aero():
    lista_brzina = [10, 15, 20, 25, 30, 35]
    lista_lift = [152, 352, 618, 974, 1408, 1926]
    lista_drag = [70, 158, 279, 436, 630, 860]
    lista_lift_coeff = [2.02, 2.04, 2.06, 2.06, 2.06, 2.06]
    lista_drag_coeff = [0.91, 0.92, 0.91, 0.92, 0.92, 0.92]
    lista_lift_front = [52, 122, 218, 342, 498, 680]
    lista_lift_body = [-23, -52, -92, -146, -210, -288]
    lista_lift_floor = [58, 132, 230, 360, 524, 710]
    lista_lift_rear = [66, 150, 264, 416, 596, 820]
    lista_cop=[1,0.99,0.98,0.98,0.975,0.975]
    
    lista_lift_over_drag = []
    for i in range(len(lista_lift)):
        lista_lift_over_drag.append(lista_lift[i]/lista_drag[i])
    percentage_front=[]
    for i in range(len(lista_cop)):
        percentage_front.append((1-(lista_cop[i]/1.530))*100)

    brzina_interp = np.linspace(min(lista_brzina), max(lista_brzina), 1000)
    
    koef_lift = np.polyfit(lista_brzina, lista_lift, 2)
    koef_drag = np.polyfit(lista_brzina, lista_drag, 2)
    

    funkcija_lift = np.poly1d(koef_lift)
    funkcija_drag = np.poly1d(koef_drag)
    
    lift_krivulja = funkcija_lift(brzina_interp)
    drag_krivulja = funkcija_drag(brzina_interp)


    plt.figure()
    plt.plot(lista_brzina, lista_lift, 'o', label='Lift')
    plt.plot(brzina_interp, lift_krivulja, '-', label='Polyfit') 
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.ylabel('Lift (N)',fontsize=25)
    plt.legend(fontsize=15)
    plt.grid(True)
    plt.title('Lift vs Speed', fontsize=20)
    plt.show()
    

    plt.figure()
    plt.plot(lista_brzina, lista_drag, 'o', label='Drag')
    plt.plot(brzina_interp, drag_krivulja, '-', label='Polyfit') 
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.ylabel('Drag (N)',fontsize=25)
    plt.legend(fontsize=15)
    plt.grid(True)
    plt.title('Drag vs Speed', fontsize=20)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.show()

    plt.figure()
    plt.plot(lista_brzina, lista_lift_coeff, label='Lift Coeff')
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.ylabel('Lift Coeff',fontsize=25)
    plt.legend(fontsize=15)
    plt.grid(True)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.title('Lift Coefficient', fontsize=20)
    plt.show()

    plt.figure()
    plt.plot(lista_brzina, lista_drag_coeff, label='Drag Coeff ')
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.ylabel('Drag Coeff',fontsize=25)
    plt.legend(fontsize=15)
    plt.grid(True)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.title('Drag Coefficient', fontsize=20)
    plt.show()

    plt.figure()
    plt.plot(lista_brzina, lista_lift_over_drag, label='Lift/Drag')
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.ylabel('Lift/Drag',fontsize=25)
    plt.legend(fontsize=15)
    plt.grid(True)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.title('Lift to Drag Ratio', fontsize=20)
    plt.show()

    plt.figure()
    plt.plot(lista_brzina, lista_lift, label='Lift ')
    plt.plot(lista_brzina, lista_lift_front, label='Lift Front')
    plt.plot(lista_brzina, lista_lift_body, label='Lift Body')
    plt.plot(lista_brzina, lista_lift_floor, label='Lift Floor')
    plt.plot(lista_brzina, lista_lift_rear, label='Lift Rear')
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.ylabel('Lift (N)',fontsize=25)
    plt.legend(fontsize=15)
    plt.title('Lift Components', fontsize=20)
    plt.grid(True)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.show()

    plt.figure()
    plt.plot(lista_brzina, percentage_front, label='Percentage Front')
    plt.xlabel('Speed (m/s)',fontsize=25)
    plt.ylabel('Percentage Front (%)',fontsize=25)
    plt.legend(fontsize=15)
    plt.grid(True)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20)
    plt.title('Percentage of Front Lift', fontsize=20)
    plt.show()

aero()