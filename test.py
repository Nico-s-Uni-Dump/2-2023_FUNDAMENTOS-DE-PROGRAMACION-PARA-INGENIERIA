import matplotlib.pyplot as plt
import numpy

tiempo = numpy.linspace(0,20,100000)

w = 2 * numpy.pi / 3
A = 2

x = A * numpy.sin(w * tiempo)
v = A * w * numpy.cos(w * tiempo)
a = A * w * 2 * numpy.sin(w * tiempo)

g1 = plt.plot(tiempo,x)
plt.setp(g1,color="r",label="x(t)")

g2 = plt.plot(tiempo,v)
plt.setp(g2,color="b",label="v(t)")

g3 = plt.plot(tiempo,a)
plt.setp(g3,color="g",label="A(t)")

plt.title("Movimiento armónico simple")
plt.xlabel("Tiempo")
plt.legend()
plt.show()