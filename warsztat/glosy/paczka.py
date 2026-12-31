# T3 w paczkach: wiele kwestii tego samego głosu naraz
import torch,torch.nn.functional as F
from chatterbox.mtl_tts import punc_norm
GLOWICE=[(12,15),(13,11),(9,2)] # głowice uwagi, które śledzą miejsce w tekście
class Uwaga: # liczy tylko trzy potrzebne wiersze uwagi, reszta modelu używa szybkiej wersji
    def __init__(s,tf): s.w=[None]*3; s.h=[tf.layers[l].self_attn.register_forward_hook(s.hak(i,l,g),with_kwargs=True) for i,(l,g) in enumerate(GLOWICE)]
    def hak(s,i,l,g):
        def f(mo,a,k,o):
            h=k.get('hidden_states',a[0] if a else None)[:,-1:]; d=mo.head_dim; c,sn=(q[:,-1:].float() for q in k['position_embeddings'])
            q=mo.q_proj(h)[...,g*d:(g+1)*d].float(); q=q*c+torch.cat([-q[...,d//2:],q[...,:d//2]],-1)*sn
            n=k['past_key_values'].layers[l].keys; n=n[0::2,g*n.size(1)//mo.config.num_attention_heads].float(); s.w[i]=(n@q[0::2].transpose(1,2)).squeeze(-1)*mo.scaling
        return f
    def wiersze(s,A): return torch.stack([w.masked_fill(A[0::2]==0,-1e9).softmax(-1) for w in s.w]).mean(0)
    def zdejmij(s): [h.remove() for h in s.h]
@torch.inference_mode()
def zetony(m,X,cfg,temp=.75,mini=.05,rep=2.0,limit=None,seed=0):
    t3=m.t3; hp=t3.hp; tf=t3.tfmr; tf.set_attn_implementation('sdpa') if hasattr(tf,'set_attn_implementation') else setattr(tf.config,'_attn_implementation','sdpa'); g=torch.Generator().manual_seed(seed)
    E=[]; B=len(X); W=[]; U=Uwaga(tf)
    with torch.autocast('cpu',dtype=torch.bfloat16):
        for x in X:
            t=m.tokenizer.text_to_tokens(punc_norm(x),language_id='pl'); t=torch.cat([t,t]); t=F.pad(F.pad(t,(1,0),value=hp.start_text_token),(0,1),value=hp.stop_text_token).long()
            s=hp.start_speech_token*torch.ones_like(t[:,:1]); e,lc=t3.prepare_input_embeds(t3_cond=m.conds.t3,text_tokens=t,speech_tokens=s,cfg_weight=cfg)
            b=t3.speech_emb(s[:,:1])+t3.speech_pos_emb.get_fixed_embedding(0); E.append(torch.cat([e,b],1).float()); W.append((lc,lc+t.size(1)))
        n=max(e.size(1) for e in E); I=torch.zeros(2*B,n,E[0].size(2)); A=torch.zeros(2*B,n,dtype=torch.long)
        for j,e in enumerate(E): I[2*j:2*j+2,n-e.size(1):]=e; A[2*j:2*j+2,n-e.size(1):]=1
        P=(A.cumsum(1)-1).clamp(min=0); past=None; ids=[[hp.start_speech_token] for _ in X]; kon=[None]*B; lim=limit or [400]*B; i=0; x=I; p=P; W=[(a+n-e.size(1),b+n-e.size(1)) for (a,b),e in zip(W,E)]; M=[dict(al=[],poz=0,k=None) for _ in X]
        while True:
            o=tf(inputs_embeds=x,attention_mask=A,position_ids=p,past_key_values=past,use_cache=True,output_hidden_states=False,return_dict=True); past=o.past_key_values
            L=t3.speech_head(o.last_hidden_state[:,-1]).float(); c,u=L[0::2],L[1::2]; L=c+cfg*(c-u)
            wi=U.wiersze(A)
            for j in range(B):
                if kon[j]: continue
                a,b=W[j]; S=b-a; r=wi[j,a:b].clone(); r[i+1:]=0; D=M[j]; D['al'].append(r); c0=int(r.argmax()); st=hp.stop_speech_token
                if -4<c0-D['poz']<7: D['poz']=c0
                if D['k'] is None and D['poz']>=S-3: D['k']=len(D['al'])
                if c0<S-3 and S>5: L[j,st]=-2**15
                if D['k'] is not None and len(D['al'])>D['k']:
                    H=torch.stack(D['al'][D['k']:])
                    if H[:,-3:].sum(0).max()>=5 or H[:,:-5].max(1).values.sum()>5: kon[j]='ogon'
                if len(ids[j])>2 and ids[j][-1]==ids[j][-2]: kon[j]='powt' if D['k'] is None else 'cisza'
                q=torch.tensor(ids[j]); v=L[j,q]; L[j,q]=torch.where(v<0,v*rep,v/rep)
            L=L/temp; pr=L.softmax(-1); L=L.masked_fill(pr<mini*pr.max(-1,keepdim=True).values,-1e9); z=torch.multinomial(L.softmax(-1),1,generator=g)
            for j in range(B):
                if kon[j]: continue
                k=int(z[j]); 
                if k==hp.stop_speech_token: kon[j]='eos'
                elif len(ids[j])>lim[j]: kon[j]='limit'
                else: ids[j].append(k)
            if all(kon): U.zdejmij(); del past,o; return [torch.tensor(q[1:]) for q in ids],kon
            i+=1; e=t3.speech_emb(z)+t3.speech_pos_emb.get_fixed_embedding(i); x=e.repeat_interleave(2,0).float(); p=P[:,-1:]+i; A=torch.cat([A,torch.ones(2*B,1,dtype=torch.long)],1)
