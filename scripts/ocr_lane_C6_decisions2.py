# coding:utf-8
from ocr_lane_C6_decisions import create,write,arc
d=create('C245_248',range(268,272))
d['corrections']=[dict(page=270,row=11,column=1,new='ts‘uɪ²² gʉ[?]³³',reason='二读横穿元音可见但具体字形编码未定；在初读候选后补局部疑问，不能据音系定为ʉ。')]
d['specific_issues']=[dict(page=270,row=5,column=2,code='SOURCE_GLYPH_REVIEW',message='第二音节末字形暂记ʁ，原书旧式近小型大写R字形，需人工核对，不按音系替换。')]
arc(d,269,9,3,'tç‘ɪ̠²¹³')
write('C245_248',d)
