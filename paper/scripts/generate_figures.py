from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
d=pd.read_csv(ROOT/'evidence/run_targets.csv'); assert len(d)==28 and d.length.sum()==9762 and (d.tbm+d.requested_protenix==10).all()
fig,ax=plt.subplots(figsize=(6.6,2.65)); bins=[10,25,50,100,200,400,800,1600,3200,6400]; ax.hist(d.length,bins=bins,color='#466c88',edgecolor='white'); ax.set_xscale('log'); ax.set_xticks([20,50,100,200,500,1000,5000],labels=['20','50','100','200','500','1000','5000']); ax.set_xlabel('Sequence length (nt)'); ax.set_ylabel('Targets'); ax.grid(axis='y',alpha=.2); fig.tight_layout(); fig.savefig(OUT/'length_distribution.pdf'); plt.close(fig)
s=d.sort_values('length'); fig,ax=plt.subplots(figsize=(7,3.1)); x=np.arange(len(s)); ax.bar(x,s.tbm,color='#466c88',label='TBM'); ax.bar(x,s.requested_protenix,bottom=s.tbm,color='#cc9567',label='Requested from Protenix'); ax.set_xticks(x,s.target_id,rotation=65,ha='right',fontsize=7); ax.set_ylabel('Internal candidate slots'); ax.set_ylim(0,12); ax.legend(ncol=2,frameon=False,loc='upper center'); fig.tight_layout(); fig.savefig(OUT/'routing.pdf'); plt.close(fig)
c=pd.read_csv(ROOT/'evidence/8ZNQ_excerpt.csv'); p=c[['x','y','z']].to_numpy(); dist=np.linalg.norm(p[:,None,:]-p[None,:,:],axis=2)
fig=plt.figure(figsize=(4.6,3.1)); ax=fig.add_subplot(111,projection='3d'); ax.plot(*p.T,color='#466c88',lw=1.6); im=ax.scatter(*p.T,c=c.resid,cmap='viridis',s=17); ax.set_xlabel('X (Å)'); ax.set_ylabel('Y (Å)'); ax.set_zlabel('Z (Å)'); ax.set_box_aspect(np.maximum(np.ptp(p,axis=0),1)); fig.colorbar(im,ax=ax,shrink=.65,pad=.12,label='Residue'); fig.tight_layout(); fig.savefig(OUT/'backbone_excerpt.pdf'); plt.close(fig)
fig,ax=plt.subplots(figsize=(4.4,3.3)); im=ax.imshow(dist,cmap='viridis',origin='lower',extent=[.5,20.5,.5,20.5]); ax.set_xlabel('Residue index'); ax.set_ylabel('Residue index'); fig.colorbar(im,ax=ax,label='Distance (Å)'); fig.tight_layout(); fig.savefig(OUT/'distance_matrix.pdf'); plt.close(fig)
print(d.length.describe()); print('slots',d.tbm.sum(),d.requested_protenix.sum(),'full',sum(d.tbm==10)); print('GC fraction excerpt',c.base.isin(['G','C']).mean()); print('adjacent excerpt median',np.median(np.linalg.norm(np.diff(p,axis=0),axis=1)))
