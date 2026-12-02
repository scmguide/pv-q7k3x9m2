# batch 3 claims (read 2026-12-02): (field, value, url, regex proving it on that page, paraphrase)
B3={
'DE':{'name':'Germany','vatLabel':'VAT (USt)','claims':[
 ('vat',19,'https://www.gesetze-im-internet.de/ustg_1980/__12.html',r'Die Steuer beträgt für jeden steuerpflichtigen Umsatz 19 Prozent',''),
 ]},
'FR':{'name':'France','vatLabel':'VAT (TVA)','claims':[
 ('vat',20,'https://www.impots.gouv.fr/international-professionnel/questions/quels-sont-les-principaux-impots-existant-en-france',r'taux normal est fixé à 20 %',''),
 ('vatnote','Two reduced VAT rates exist (10% and 5.5%) for specific goods and services','https://www.impots.gouv.fr/international-professionnel/questions/quels-sont-les-principaux-impots-existant-en-france',r'deux taux réduits \(10 % et 5,5 %\)',''),
 ]},
'ES':{'name':'Spain','vatLabel':'VAT (IVA)','claims':[
 ('vat',21,'https://sede.agenciatributaria.gob.es/Sede/iva/calculo-iva-repercutido-clientes/tipos-impositivos-iva.html',r'El tipo general de IVA es el 21%',''),
 ('vatnote','Reduced VAT rates of 10% and 4% apply to certain goods; some operations are at 0%','https://sede.agenciatributaria.gob.es/Sede/iva/calculo-iva-repercutido-clientes/tipos-impositivos-iva.html',r'Los tipos reducidos vigentes son el 10% y el 4%',''),
 ]},
'NL':{'name':'Netherlands','vatLabel':'VAT (BTW)','claims':[
 ('vat',21,'https://www.belastingdienst.nl/wps/wcm/connect/bldcontenten/belastingdienst/business/vat/vat_in_the_netherlands/calculating_vat/vat_tariffs',r'21% tariff is also called the high or general tariff',''),
 ('vatnote','A low tariff of 9% applies to many common products such as food, medicines and books; a 0% tariff exists for specific cases','https://www.belastingdienst.nl/wps/wcm/connect/bldcontenten/belastingdienst/business/vat/vat_in_the_netherlands/calculating_vat/vat_tariffs',r'9% tariff is also called the low tariff',''),
 ]},
'IT':{'name':'Italy','vatLabel':'VAT (IVA)','claims':[
 ('vat',22,'https://www.agenziaentrate.gov.it/portale/iva-regole-generali-aliquote-esenzioni-pagamento/norme-generali-e-aliquote',r'aliquota ordinaria Iva è del 22%',''),
 ]},
}
