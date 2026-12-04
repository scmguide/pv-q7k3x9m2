# batch 5 claims (read 2026-12-04): (field, value, url, regex proving it on that page, paraphrase)
B5={
'BE':{'name':'Belgium','vatLabel':'VAT (BTW/TVA)','claims':[
 ('vat',21,'https://finance.belgium.be/en/enterprises/vat/vat-obligation/rates-and-calculation/vat-rates',r'standard rate: 21%',''),
 ('vatnote','Intermediate rate 12% and reduced rate 6% apply to certain goods and services','https://finance.belgium.be/en/enterprises/vat/vat-obligation/rates-and-calculation/vat-rates',r'intermediate rate: 12%',''),
 ]},
'SE':{'name':'Sweden','vatLabel':'VAT (moms)','claims':[
 ('vat',25,'https://www.skatteverket.se/foretag/moms/saljavarorochtjanster/momssatserochundantagfranmoms.4.58d555751259e4d66168000409.html',r'25 procent moms på nästan alla varor och tjänster',''),
 ('vatnote','Reduced rates of 12% and 6% apply to certain goods and services','https://www.skatteverket.se/foretag/moms/saljavarorochtjanster/momssatserochundantagfranmoms.4.58d555751259e4d66168000409.html',r'12 procent eller 6 procent',''),
 ]},
'DK':{'name':'Denmark','vatLabel':'VAT (moms)','claims':[
 ('vat',25,'https://info.skat.dk/data.aspx?oid=1921136',r'Afgiften udgør 25 pct\. af afgiftsgrundlaget',''),
 ]},
'PL':{'name':'Poland','vatLabel':'VAT','claims':[
 ('vat',23,'https://podatki.gov.pl/en/value-added-tax/general-vat-rules-and-rates',r'The standard VAT rate is 23%',''),
 ]},
}
