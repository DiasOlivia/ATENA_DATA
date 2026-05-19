# -*- coding: utf-8 -*-
"""
Created on Wed Jan 14 09:04:23 2026

@author: U3KZ
"""

import numpy as np
from dlisio import dlis
def carregar_pocos(conjunto_de_pocos):
    
    dados={}

    with dlis.load(conjunto_de_pocos+'.dlis') as file:
        for d in file:
                          
                
            frame = d.object('FRAME','60B')
            canais= frame.curves()                 
                        
            #Coletanto o nome do poço e ajustando a unidade da profundidade
            nome_poco=d.channels[0].name[-1]                                      
            depth = canais['TDEP'+str(nome_poco)]* 0.00254                     
            
            if nome_poco='A':
                #Dicionário com nome do poço e curvas
                    dados[nome_poco]={}
                    dados[nome_poco]['PROF']=depth.reshape(-1,1) 
                
                    for ind in d.channels:#[1:-2:1]:
                        dados[nome_poco][ind.name]=canais[ind.name].reshape(-1,1)
                 
                #Ajustando e renomeando os arrays    
                    dados[nome_poco]['WF']=canais['WF_MPS_FAR']
                    dados[nome_poco]['WF_STO']=canais['WF_MST']
                    dados[nome_poco]['IMG_AMP']=canais['IMAGE_AMP']
                    dados[nome_poco]['IMG_TT']=canais['TT_IMG']
                    dados[nome_poco]['IMG_SEG']=canais['IMAGE_SEG']
                
            else:
            #Dicionário com nome do poço e curvas
                dados[nome_poco]={}
                dados[nome_poco]['PROF']=np.flip(depth.reshape(-1,1)) 
            
                for ind in d.channels:#[1:-2:1]:
                    dados[nome_poco][ind.name]=np.flip(canais[ind.name].reshape(-1,1))
             
            #Ajustando e renomeando os arrays    
                dados[nome_poco]['WF']=np.flip(canais['WF_MPS_FAR'],axis=0)
                dados[nome_poco]['WF_STO']=np.flip(canais['WF_MST'],axis=0)
                dados[nome_poco]['IMG_AMP']=np.flip(canais['IMAGE_AMP'],axis=0)
                dados[nome_poco]['IMG_TT']=np.flip(canais['TT_IMG'],axis=0)
                dados[nome_poco]['IMG_SEG']=np.flip(canais['IMAGE_SEG'],axis=0)
            
            #Tirando do carregamento informação não necessária
            del dados[nome_poco]['TDEP'+str(nome_poco)]
            del dados[nome_poco]['GR_CURVAS']
            del dados[nome_poco]['WF_MPS_FAR']
            del dados[nome_poco]['WF_MST']
            del dados[nome_poco]['IMAGE_AMP']
            del dados[nome_poco]['TT_IMG']
            del dados[nome_poco]['IMAGE_SEG']   
            del dados[nome_poco]['WF_MPS_LOWER']   
            del dados[nome_poco]['WF_MPS_UPPER']   
            
          
                            
    return dados


