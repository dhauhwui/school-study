import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
plt.style.use("ggplot")
plt.rcParams['font.sans-serif'] = ['SimHei']
val1=[4,1,4.5,2]
val2=[1,3,4,5]
val3=[2,3,3,3]
feature=['医疗情况','经济情况','平均房价','天气情况']
N=len(val1)
angles = np.linspace(0,2*np.pi,N,endpoint=False)
val1=np.concatenate((val1, [val1[0]]))
val2=np.concatenate((val2, [val2[0]]))
val3=np.concatenate((val3, [val3[0]]))
angles=np.concatenate((angles,[angles[0]]))
ax=plt.subplot(111,polar=True)
ax.plot(angles,val1,'ro',lw=2,label='六盘水')
ax.fill(angles,val1,color='pink',alpha=0.5)
ax.plot(angles,val2,'bo',lw=2,label='遵义')
ax.fill(angles,val2,color='red',alpha=0.5)
ax.plot(angles,val3,'b*',lw=2,label='铜仁')
ax.fill(angles,val3,color='blue',alpha=0.5)
ax.set_thetagrids(angles[1:]*180/np.pi,feature)
plt.legend()
plt.ylim(0,5)
plt.title('城市对比',y=1.1)
plt.show()