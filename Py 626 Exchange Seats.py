# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Seat = pd.DataFrame({'id':[1,2,3,4,5], \
    'student':['Abbot','Doris', 'Emerson', 'Green', 'Jeams']})

for i in range(Seat.shape[0]):
    if (i + 1) % 2 == 0:                      # 偶数 id → 往前一位
        Seat.loc[i, 'id'] = i                 # = (i+1) - 1
    elif (i + 1) == Seat.shape[0]:            # 最后一个奇数 → 不动
        Seat.loc[i, 'id'] = i + 1
    else:                                     # 其余奇数 → 往后一位
        Seat.loc[i, 'id'] = i + 2
