# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

ActorDirector = pd.DataFrame({'actor_id':[1,1,1,1,1,2,2], \
    'director_id':[1,1,1,2,2,1,1], \
    'timestamp': [0,1,2,3,4,5,6]})

ActorDirector['occurance']=ActorDirector.groupby(['actor_id', 'director_id'])['timestamp'].transform('nunique')

ActorDirector[ActorDirector['occurance']>2].drop_duplicates(subset=['actor_id', 'director_id'])[['actor_id', 'director_id']]