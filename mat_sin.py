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