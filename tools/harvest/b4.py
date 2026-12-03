# batch 4 claims (read 2026-12-03): (field, value, url, regex proving it on that page, paraphrase)
B4={
'IE':{'name':'Ireland','vatLabel':'VAT','claims':[
 ('vat',23,'https://www.revenue.ie/en/vat/vat-rates/historical-vat-rates/index.aspx',r'1 January 2025 \| 23 \| 13\.5',''),
 ('vatnote','Reduced rates of 13.5% and 9% apply to certain goods and services','https://www.revenue.ie/en/vat/vat-rates/historical-vat-rates/index.aspx',r'1 January 2025 \| 23 \| 13\.5 \| 9',''),
 ]},
'FI':{'name':'Finland','vatLabel':'VAT (ALV)','claims':[
 ('vat',25.5,'https://www.vero.fi/en/businesses-and-corporations/taxes-and-charges/vat/rates-of-vat/',r'general VAT rate.{0,2}25\.5%',''),
 ('vatnote','The general rate rose from 24% to 25.5% in September 2024; reduced rates of 14% and 10% exist','https://www.vero.fi/en/businesses-and-corporations/taxes-and-charges/vat/rates-of-vat/',r'changed from 24% to 25\.5',''),
 ]},
'CN':{'name':'China','vatLabel':'VAT','claims':[
 ('vat',13,'https://www.chinatax.gov.cn/n810219/n810744/n4016641/n4016661/c4162236/content.html',r'税率调整为13%',''),
 ('vatnote','A 9% rate applies to specified categories (reduced from 10% by the same 2019 announcement); a 6% rate also exists','https://www.chinatax.gov.cn/n810219/n810744/n4016641/n4016661/c4162236/content.html',r'税率调整为9%',''),
 ]},
'KR':{'name':'South Korea','vatLabel':'VAT','claims':[
 ('vat',10,'https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7696',r'모든 업종 \| 10%',''),
 ]},
}
