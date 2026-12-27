import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d
x=np.arange(0,20,0.1)
y=np.sin(x)
z=y*np.sin(x)
c=x+y
fig=plt.figure()
ax=plt.axes(projection='3d')
ax.scatter(x,y,z,c=c)
ax.set_title('3d sin wave ')
plt.show()
fig=plt.figure()
ax=plt.axes(projection='3d')
z=np.linspace(0,15,1000)
x=np.sin(z)
y=np.cos(z)
ax.plot3D(x,y,z,'gray')
ax.set_title('3d line plot ')
plt.show()