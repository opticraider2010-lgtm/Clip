"""python get_voice.py : downloads the free voice engine (Chatterbox Turbo, MIT licence, about 725 MB) into cbt/"""
import os,urllib.request
U='https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX/resolve/main/'; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'cbt'); os.makedirs(D+'/onnx',exist_ok=True)
F=['config.json','generation_config.json','preprocessor_config.json','tokenizer.json','tokenizer_config.json']+[f'onnx/{n}_q4.onnx{e}' for n in('embed_tokens','language_model','conditional_decoder','speech_encoder') for e in('','_data')]
for f in F:
    p=f'{D}/{f}'
    if os.path.exists(p): print('have',f); continue
    print('getting',f,flush=True); urllib.request.urlretrieve(U+f,p+'.part'); os.replace(p+'.part',p)
print('done')
