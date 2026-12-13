"""Public India directory snapshot. No live address or booking claims.
Sources: https://www.urbancompany.com/quick-links/ahmedabad-free-dc
and https://www.urbancompany.com/delhi-insta-help (Serving in).
City and menu keys point to the corresponding public pages under ROOT.
"""
import re
from html import escape
from service_language import clarify, normalize
ROOT = "https://www.urbancompany.com/"
LABELS = ["Salon Prime for Women","Salon Prime for Men","Cleaning","AC & Appliance Repair","Electrician, plumber & carpenter","Native Water Purifier","Threading","Sofa cleaning","Spatula waxing","Washing machine check-up","Tap repair","Classic cleaning (2 bathrooms)","Full arms & underarms waxing","Haircut for men","Candle spa pedicure","Matcha detox ritual","Classic bathroom cleaning","Appliance cleaning package","Microwave cleaning","Peel-off face waxing","Foam-jet AC service","Gas refill & check-up","Washing machine jet service","Flush tank repair","Toilet seat cover installation","Beard trimming & styling","Beard color (with product)","Skin brightening facial","Charcoal de-toxifying cleanup","Face & neck detan","Chocolate & vanilla sole rejuvenating pedicure","Native M3 Pro","Native M3","Native M2 Pro","Native M1 Pro","Native M1","Native M0","Cherry blossom glow ritual","Korean Plant-peptide brightening facial","Roll-on waxing","InstaHelp by UC","Women's Salon & Spa","Men's Salon & Massage","Cleaning & Pest Control","Wall Makeover","Painting & Upgrade","Native Smart Lock","Native Air Conditioner","Bathroom & Kitchen Cleaning","Hair Studio for Women","AC Service & Repair","Intense bathroom cleaning","Stress relief Swedish massage","Firming Wine glow facial","Top-to-toe stress relief massage","Deep tissue massage","Full body massage & scrub","Elderly care massage","Stretch therapy","Head & shoulder massage","Quick comfort therapy","Leg relief massage","Back relief massage","Holistic de-stress massage","Head, neck & shoulder massage","Painting & Waterproofing","Full Home/ Book by Room Cleaning","Furnished apartment - Home deep cleaning","Dining table & chairs cleaning","Partial home cleaning","","Spatula waxing","Water Purifier Service & Installation","Deep chimney service","Geyser service","TV check-up","Microwave check-up","Switch replace/install","Electrician consultation","Drill (per hole)","Plumber consultation","Painting & Water - proofing","Full Home/ By Room Cleaning","Stove Service & Repair","Full home painting","Laptop Repair","Living & Bedroom Cleaning","Intense cleaning (2 bathroom)","Ceiling fan cleaning","New switchbox / switchboard installation","At home consultation","Regular chimney cleaning","Intense cleaning (3 bathroom)","Head massage","Foot massage","Refrigerator check-up","Gas stove/hob check-up","Fan repair","Double bed assembly","Clean shave","AC repair","Plumbers","Wall Panels","Kitchen Cleaning","Air Purifier Service","Spa Ayurveda","Fabric sofa cleaning","Fan cleaning","Unfurnished apartment - Home deep cleaning","Kitchen/Bathroom pest control (includes utensil removal)","Cirepil PR Visage face wax","Abhyangam full body stress relief massage","Abhyangam neck-to-toe stress relief massage","Large appliances","Kitchen sink cleaning","Ceiling & fan cobweb dusting (upto 1 room)","Mirror cleaning (additional)","Washbasin cleaning (additional)","Wall makeover","Cockroach control (includes utensil removal)","Cockroach control (no utensil removal)","Electricians","AC uninstallation","Ottoman","Carpenters consultation","Haircut for boys","Switchboard/switchbox repair","Fan repair (ceiling/exhaust/wall)","Bulb/tubelight holder installation","Home Painting","Crystal rose pedicure","Painting & Water proofing","Weekly / Bi-monthly Bathroom Cleaning","Drill & hang (wall decor)","Carpet cleaning","Flush tank repair (external PVC)","Women's Salon","Massage for Men","Sofa & Carpet Cleaning","Spa for Women","Gas stove check-up","Book a carpenter","Décor installation (Small)","Vedic signature full body pain relief massage","Washing machine installation","Mattress cleaning","Salon Prime","Bathroom Cleaning","Spatula waxing (Full arms, legs & underarms)","Flush tank repair (concealed)","Bathroom drainage removal","Socket replace/install","Roll-on waxing (Full arms & legs, underarm)","Jet spray installation","Switch/socket replacement","Door lock repair","Roll-on waxing (Full arms, legs & underarms)","Deep tissue pain relief massage","Wall panels consultation (Statement walls)","Grooming essentials","Spatula waxing (Full arms & legs, Underarm)","Cupboard repair & installation","Wall shelf installation","Door repair","Decorative lights installation (per 5m)","Minor wooden door repair","","Jet spray repair/replacement","Cabinet assembly","Electrician"]
# Each item encodes label index, displayed charge and duration.
CITIES = {
    "Agra": ["agra","0|1|2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|11|12|13:₹259:30 mins|14|15|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹599:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|148:Starts at ₹599:60 mins"],
    "Ahmedabad": ["ahmedabad","5|6:Starts at ₹99:10 mins|7:Starts at ₹499:40 mins|9:Starts at ₹199:60 mins|10:₹139:5 mins|12:Starts at ₹349:25 mins|13:₹459:45 mins|20:Starts at ₹625:60 mins|46|48|49|50|51:Starts at ₹499:10 mins|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|69:Starts at ₹2,548:45 mins|72:Starts at ₹299:15 mins|73:Starts at ₹1,259:45 mins|75:Starts at ₹249:60 mins|82|95:Starts at ₹199:60 mins|99:₹199:20 mins|126:₹110:30 mins|133:₹129:10 mins|145:Starts at ₹449:60 mins|152:Starts at ₹1,399:60 mins|153:₹139:30 mins|154:₹109:10 mins|155:₹259:30 mins"],
    "Ajmer": ["ajmer","5"],
    "Akola": ["akola","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Aligarh": ["aligarh","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Alwar+rewari": ["alwar","0|5|8|12:Starts at ₹389:25 mins|15:₹1,849:60 mins|37:₹1,799:60 mins|38:₹1,849:30 mins|39|148:Starts at ₹599:60 mins|156:Starts at ₹749:60 mins"],
    "Ambala": ["ambala","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Amravati": ["amravati","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Amritsar": ["amritsar","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Anantapur": ["anantapur",""],
    "Aurangabad": ["aurangabad","5"],
    "Baleshwar": ["baleshwar",""],
    "Ballia": ["ballia",""],
    "Banas Kantha": ["banas%20Kantha",""],
    "Bangalore": ["bangalore","3|4|5|6:Starts at ₹99:10 mins|9:Starts at ₹199:60 mins|10:Starts at ₹129:30 mins|13:₹459:45 mins|19:Starts at ₹89:30 mins|25:₹199:25 mins|40:Starts at ₹49|41|42|43|44|45|46|47|49|50|52:Starts at ₹1,319:60 mins|67:Starts at ₹3,499:45 mins|72:Starts at ₹299:15 mins|77:Starts at ₹79:30 mins|78:₹49:35 mins|79:Starts at ₹79:10 mins|80:₹49:30 mins|82|83|85|87:₹958:10 mins|88:₹99:15 mins|95:Starts at ₹199:60 mins|98:Starts at ₹599|108:Starts at ₹3,199|109:Starts at ₹1,499:30 mins|110:Starts at ₹199:10 mins|111:Starts at ₹1,329:60 mins|124:₹49:20 mins|140:₹199:45 mins|143:Starts at ₹1,429:60 mins|157:Starts at ₹1,469:60 mins|158:₹49:60 mins|159:Starts at ₹758:45 mins"],
    "Bareilly": ["bareilly","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Bathinda": ["Bathinda","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Beed": ["beed",""],
    "Begusarai": ["begusarai","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Bhagalpur": ["bhagalpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Bhandara": ["bhandara","31"],
    "Bharatpur": ["Bharatpur","5"],
    "Bharuch": ["bharuch","5"],
    "Bhilwara": ["Bhilwara","5"],
    "Bhojpur": ["bhojpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Bhopal": ["bhopal","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹680:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|41|42|46|48|49|50|51:Starts at ₹499:15 mins|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61|148:Starts at ₹599:60 mins"],
    "Bhubaneswar": ["bhubaneswar","10:Starts at ₹49:30 mins|13:₹259:30 mins|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|52:Starts at ₹1,319:60 mins|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins"],
    "Bilaspur": ["bilaspur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Bulandshahr": ["Bulandshahr",""],
    "Buldhana": ["buldhana",""],
    "Cachar": ["Cachar","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Chandauli": ["Chandauli","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Chandigarh Tricity": ["chandigarh","2|3|4|5|6:Starts at ₹99:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹59:30 mins|12|13:₹259:30 mins|14|22|25:₹199:25 mins|41|42|48|49|51:Starts at ₹499:60 mins|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|65|66|67:Starts at ₹3,999:45 mins|68:Starts at ₹449:40 mins|69:Starts at ₹2,548:45 mins|70|71|72:Starts at ₹299:15 mins|73:Starts at ₹1,319:45 mins|74:Starts at ₹599:60 mins|75:Starts at ₹249:60 mins|76:Starts at ₹199:60 mins|77:Starts at ₹49:30 mins|78:₹49:35 mins|79:Starts at ₹49:10 mins|80:₹49:30 mins|124:₹49:20 mins|148:Starts at ₹599:60 mins|160:Starts at ₹1,039:15 mins"],
    "Chandrapur": ["chandrapur",""],
    "Chennai": ["chennai","3|4|5|6:Starts at ₹49:10 mins|9:Starts at ₹199:60 mins|10:Starts at ₹149:30 mins|12|13:₹459:45 mins|20:Starts at ₹730:60 mins|22|41|42|43|46|47|49|50|52:Starts at ₹1,469:60 mins|67:Starts at ₹3,499:45 mins|70|72:Starts at ₹299:15 mins|75:Starts at ₹249:60 mins|81|82|83|84|85|86|87:₹1,018:60 mins|88:₹99:15 mins|89:Starts at ₹149:40 mins|90|91|92|93:Starts at ₹249:10 mins|94:₹549:20 mins|95:Starts at ₹199:60 mins|96:Starts at ₹160:45 mins|97:Starts at ₹149:20 mins|98:Starts at ₹599|99:₹199:20 mins|125:₹459:45 mins"],
    "Chhindwara": ["Chhindwara","5"],
    "Chikkaballapur": ["chikkaballapur",""],
    "Chitradurga": ["chitradurga","5"],
    "Coimbatore": ["coimbatore","0|3|4|5|6:Starts at ₹49:10 mins|7|8|9:Starts at ₹199:60 mins|10:Starts at ₹59:30 mins|12|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹1,045:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹149:60 mins|24:₹99:30 mins|48|51:Starts at ₹529:60 mins|53|77:Starts at ₹49:30 mins|93:Starts at ₹249:10 mins|100:Starts at ₹315:30 mins|148:Starts at ₹699:60 mins"],
    "Cuttack": ["cuttack","101|48|5|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins"],
    "Dakshina Kannada": ["Dakshina%20Kannada",""],
    "Darjeeling": ["darjeeling","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Davanagere": ["davanagere","5"],
    "Dehradun": ["dehradun","10:Starts at ₹49:30 mins|13:₹259:30 mins|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|52:Starts at ₹1,319:60 mins|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins"],
    "Delhi NCR": ["delhi-ncr","3|4|5|6:Starts at ₹99:10 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹129:30 mins|12|13:₹459:45 mins|25:₹199:25 mins|40:Starts at ₹49|41|42|43|45|46|47|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|67:Starts at ₹3,899:50 mins|70|72:Starts at ₹299:15 mins|73:Starts at ₹1,319:45 mins|74:Starts at ₹599:60 mins|75:Starts at ₹249:60 mins|77:Starts at ₹89:30 mins|78:₹49:35 mins|80:₹49:30 mins|82|83|84|85|86|87:₹958:60 mins|88:₹99:15 mins|90|92|100:Starts at ₹315:30 mins|102|103|104|105|106|107|108:Starts at ₹3,599:15 mins|109:Starts at ₹1,399:30 mins|110:Starts at ₹199:10 mins|111:Starts at ₹1,329:60 mins|112:₹899:40 mins|141:₹99:20 mins|143:Starts at ₹1,429:60 mins|148:Starts at ₹699:60 mins|158:₹49:60 mins|159:Starts at ₹758:45 mins|161:Starts at ₹99:10 mins|162:₹249:30 mins"],
    "Dindigul": ["dindigul",""],
    "Erode": ["erode","5"],
    "Etawah": ["etawah","5"],
    "Firozabad": ["firozabad","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Ganjam": ["ganjam","5"],
    "Gaya": ["gaya",""],
    "Ghazipur": ["Ghazipur","5"],
    "Gondia": ["gondia","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Gorakhpur": ["gorakhpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34"],
    "Guntur Rural": ["Guntur%20Rural",""],
    "Guntur": ["guntur","0|4|5|6:Starts at ₹49:10 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹835:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|48|53|87:₹979:60 mins|88:Starts at ₹99:20 mins|113|114:₹99:15 mins|115:₹199:25 mins|116:₹59:10 mins|117:₹89:10 mins|148:Starts at ₹599:60 mins"],
    "Gurdaspur": ["Gurdaspur",""],
    "Guwahati": ["guwahati","5|7:Starts at ₹499:40 mins|10:Starts at ₹49:30 mins|13:₹259:30 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|52:Starts at ₹1,319:60 mins|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins"],
    "Gwalior": ["gwalior","5"],
    "Hapur": ["hapur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Hassan": ["hassan","5"],
    "Hazaribagh": ["Hazaribagh","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Hisar": ["hisar","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "hunsur": ["hunsur",""],
    "Hyderabad": ["hyderabad","3|4|5|6:Starts at ₹99:10 mins|9:Starts at ₹199:60 mins|10:Starts at ₹129:30 mins|12:Starts at ₹349:25 mins|13:Starts at ₹459:60 mins|14|22|40:Starts at ₹49|41|42|43|46|47|49|50|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|67:Starts at ₹3,899:45 mins|70|72:Starts at ₹299:15 mins|74:Starts at ₹599:60 mins|77:Starts at ₹79:30 mins|78:₹49:35 mins|80:₹49:30 mins|81|82|83|84|85|86|87:₹978:60 mins|88:₹99:15 mins|90|92|93:Starts at ₹349:10 mins|95:Starts at ₹199:60 mins|98:Starts at ₹599|100:Starts at ₹315:30 mins|102|106|107|108:Starts at ₹3,599|111:Starts at ₹1,329:60 mins|118|119:Starts at ₹1,249:15 mins|120:Starts at ₹999:45 mins|125:₹259:30 mins|140:₹149:45 mins|141:₹49:20 mins|143:Starts at ₹1,429:60 mins|158:₹49:60 mins|159:Starts at ₹758:45 mins|163:Starts at ₹99:15 mins"],
    "Indore": ["indore","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹680:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|41|42|48|49|50|51:Starts at ₹499:15 mins|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61|77:Starts at ₹49:30 mins|148:Starts at ₹599:60 mins"],
    "Jabalpur": ["jabalpur","0|2|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|10:Starts at ₹49:30 mins|12|14|15|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|51:Starts at ₹519:60 mins|53|100:Starts at ₹315:30 mins|121|122:Starts at ₹680:60 mins|148:Starts at ₹599:60 mins"],
    "Jaipur": ["jaipur","2|3|4|5|6:Starts at ₹99:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹59:30 mins|13:₹459:45 mins|14|22|23:Starts at ₹149:60 mins|41|42|46|47|48|49|51:Starts at ₹499:60 mins|52:Starts at ₹1,319:60 mins|53|55:Starts at ₹1,469:60 mins|65|70|71|72:Starts at ₹299:15 mins|73:Starts at ₹1,319:45 mins|74:Starts at ₹599:60 mins|75:Starts at ₹249:60 mins|77:Starts at ₹49:30 mins|78:₹49:35 mins|79:Starts at ₹49:10 mins|95:Starts at ₹199:60 mins|102|123:₹149:15 mins|124:₹49:20 mins|125:₹259:30 mins|148:Starts at ₹599:60 mins|160:Starts at ₹1,039:15 mins"],
    "Jalandhar": ["jalandhar",""],
    "Jalgaon": ["jalgaon","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Jalna": ["jalna","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Jammu": ["jammu","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Jamshedpur": ["jamshedpur","0|2|4|5|6:Starts at ₹49:10 mins|7|8|10:Starts at ₹49:30 mins|11|12|13:₹259:30 mins|14|15|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|51:Starts at ₹519:60 mins|53|72|148:Starts at ₹599:60 mins"],
    "Jaunpur": ["jaunpur","5"],
    "Jhajjar": ["Jhajjar","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36"],
    "Jhansi": ["jhansi","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Jodhpur": ["jodhpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Junagadh": ["junagadh",""],
    "Kalaburgi": ["kalaburgi","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Kancheepuram": ["Kancheepuram",""],
    "Kanpur": ["kanpur","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|41|42|46|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins|77:Starts at ₹49:30 mins|148:Starts at ₹599:60 mins"],
    "Karnal": ["karnal",""],
    "Karnataka_Central": ["Karnataka_Central",""],
    "Karur": ["karur",""],
    "Khammam": ["khammam","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Khandwa": ["Khandwa","5"],
    "Kheri": ["Kheri","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Kochi": ["kochi","0|5|6:Starts at ₹49:10 mins|8|12|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹940:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|48|51:Starts at ₹529:60 mins|53|72:Starts at ₹299:15 mins|88:Starts at ₹99:20 mins|93:Starts at ₹249:10 mins|114:₹99:15 mins|115:₹199:25 mins|116:₹59:10 mins|117:₹89:10 mins|126:₹109:30 mins|127:₹189:30 mins|128:₹109:20 mins|148:Starts at ₹699:60 mins"],
    "Kolar": ["Kolar",""],
    "Kolhapur": ["kolhapur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Kolkata": ["kolkata","3|4|5|6:Starts at ₹49:10 mins|9:Starts at ₹199:60 mins|12|13:₹259:30 mins|14|20:Starts at ₹625:60 mins|22|40|41|42|43|46|47|49|50|52|67:Starts at ₹3,999:55 mins|81|82|83|85|86|87:₹958:5 mins|88:₹99:15 mins|90|91:Starts at ₹399:45 mins|105|106|107|119|129|130:Starts at ₹759:15 mins"],
    "Kota": ["kota","0|5|8|12:Starts at ₹389:25 mins|15:₹1,849:60 mins|37:₹1,799:60 mins|38:₹1,849:30 mins|39|148:Starts at ₹599:60 mins|156:Starts at ₹749:60 mins"],
    "Krishnagiri": ["krishnagiri",""],
    "Kurnool": ["kurnool",""],
    "Latur": ["Latur","5"],
    "Lucknow": ["lucknow","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:₹139:5 mins|12|13:₹259:30 mins|20:Starts at ₹625:60 mins|22|41|42|46|47|48|49|50|51:Starts at ₹499:15 mins|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|58:₹379:15 mins|66|67:Starts at ₹3,999:45 mins|69:Starts at ₹2,548:45 mins|72:Starts at ₹299:15 mins|73:Starts at ₹1,319:45 mins|74:Starts at ₹599:60 mins|81|90|95:Starts at ₹199:60 mins|111:Starts at ₹1,329:60 mins|125:₹259:30 mins|126:₹110:30 mins|131|132|133:₹129:10 mins|134:Starts at ₹449:60 mins|135:₹99:30 mins|148:Starts at ₹599:60 mins|164:₹119:30 mins|165:₹179:30 mins"],
    "Ludhiana": ["ludhiana","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|10:Starts at ₹49:30 mins|11|12|13:₹259:30 mins|14|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹730:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|42|46|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins|77:Starts at ₹49:30 mins|78:₹49:35 mins|136|148:Starts at ₹599:60 mins"],
    "Madurai": ["madurai",""],
    "Mahbubnagar": ["mahbubnagar",""],
    "Mahesana": ["Mahesana","5"],
    "Maldah": ["Maldah","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Mancherial": ["Mancherial",""],
    "Mau": ["Mau",""],
    "Meerut": ["meerut","2|3|4|5|7:Starts at ₹499:40 mins|10:Starts at ₹49:30 mins|13:₹259:30 mins|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹730:60 mins|21:₹3,000:30 mins|22|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins"],
    "Mirzapur": ["Mirzapur",""],
    "Moradabad": ["moradabad","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Mumbai": ["mumbai","3|4|5|6:Starts at ₹99:10 mins|9:Starts at ₹199:60 mins|10:Starts at ₹129:30 mins|13:₹459:45 mins|20:Starts at ₹625:60 mins|25:₹199:25 mins|40:Starts at ₹49|41|42|43|46|47|49|50|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|67:Starts at ₹3,999:45 mins|72:Starts at ₹299:15 mins|75:Starts at ₹249:60 mins|76:Starts at ₹199:60 mins|77:Starts at ₹79:30 mins|81|82|84|85|86|87:₹918:60 mins|88:₹99:15 mins|95:Starts at ₹199:60 mins|97:Starts at ₹149:30 mins|102|104|105|108:Starts at ₹3,699|110:Starts at ₹199:10 mins|111:Starts at ₹1,329:60 mins|112:₹899:40 mins|118|140:₹149:45 mins|141:₹49:20 mins|142:Starts at ₹79:10 mins|143:Starts at ₹1,429:60 mins|148:Starts at ₹699:60 mins|158:₹49:60 mins|159:Starts at ₹758:45 mins|166:Starts at ₹88:45 mins|167:Starts at ₹199:30 mins|168:Starts at ₹499:20 mins"],
    "Murud (Raigad)": ["murud%20%28Raigad%29",""],
    "Muzaffarpur": ["muzaffarpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Mysore": ["mysore","0|5|8|12:Starts at ₹389:25 mins|15:₹1,849:60 mins|37:₹1,799:60 mins|38:₹1,849:30 mins|39|148:Starts at ₹599:60 mins|156:Starts at ₹749:60 mins"],
    "Nagpur": ["nagpur","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹730:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|42|48|50|51:Starts at ₹499:15 mins|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|66|77:Starts at ₹49:30 mins|80:₹49:30 mins|136|148:Starts at ₹599:60 mins"],
    "Naini Tal": ["naini%20Tal",""],
    "Nalanda": ["nalanda","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Nanded": ["nanded","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Nandurbar": ["Nandurbar",""],
    "Nashik": ["nashik","3|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|10:Starts at ₹49:30 mins|12|14|15|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹730:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|50|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins|136|137|138|139|148:Starts at ₹599:60 mins"],
    "Nellore": ["nellore",""],
    "Nizamabad": ["nizamabad",""],
    "North Goa": ["north%20goa",""],
    "Palakkad district": ["palakkad%20district",""],
    "Palghar": ["Palghar",""],
    "Patiala": ["patiala","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Patna": ["patna","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|41|42|46|47|48|49|50|52:Starts at ₹1,319:60 mins|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62|148:Starts at ₹599:60 mins"],
    "Peddapalli": ["Peddapalli",""],
    "Prakasam": ["prakasam",""],
    "Pratapgarh": ["Pratapgarh",""],
    "Prayagraj": ["prayagraj","10|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23|24|88:Starts at ₹99:20 mins|114:₹99:15 mins|115:₹199:25 mins|116:₹59:10 mins|117:₹89:10 mins"],
    "Puducherry": ["puducherry",""],
    "Pune": ["pune","3|4|5|6:Starts at ₹99:10 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹129:30 mins|12|13|22|40:Starts at ₹49|41|42|43|46|47|49|50|52:Starts at ₹1,319:60 mins|55:Starts at ₹1,469:60 mins|67:Starts at ₹3,999:45 mins|70|72:Starts at ₹299:15 mins|76:Starts at ₹199:60 mins|77:Starts at ₹79:30 mins|80:₹99:30 mins|81|82|83|84|85|86|87:₹958:60 mins|88:₹99:15 mins|90|92|95:Starts at ₹199:60 mins|97:Starts at ₹149:30 mins|103|105|106|107|108:Starts at ₹3,699|110:Starts at ₹199:10 mins|111:Starts at ₹1,329:60 mins|112:₹899:40 mins|119:Starts at ₹1,249:15 mins|120:Starts at ₹998:45 mins|140:₹99:45 mins|141:₹99:20 mins|142:Starts at ₹79:10 mins|143:Starts at ₹1,429:60 mins|148:Starts at ₹699:60 mins|166:Starts at ₹66:45 mins"],
    "PURBA BARDHAMAN": ["purba%20bardhaman",""],
    "PURBI CHAMPARAN": ["purbi%20champaran",""],
    "raigad": ["raigad",""],
    "Raipur": ["raipur","0|2|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹730:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|51:Starts at ₹519:15 mins|53|72|148:Starts at ₹599:60 mins"],
    "Rajahmundry": ["rajahmundry","0|3|4|5|6:Starts at ₹49:10 mins|8|9:Starts at ₹199:60 mins|10|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹940:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23|24|46|48|87:₹979:15 mins|88:Starts at ₹99:20 mins|114:₹99:15 mins|115:₹199:25 mins|116:₹59:10 mins|117:₹89:10 mins|148:Starts at ₹599:60 mins"],
    "Ramanagara": ["ramanagara",""],
    "Ranchi": ["ranchi","5|10:Starts at ₹49:30 mins|13:₹259:30 mins|16:Starts at ₹429:60 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|52:Starts at ₹1,319:60 mins|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins"],
    "Ratlam": ["ratlam","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Ratnagiri": ["Ratnagiri",""],
    "sagar": ["Sagar","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Saharsa": ["saharsa","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Salem": ["salem",""],
    "Samastipur": ["samastipur","31:Starts at ₹26,199|32:Starts at ₹22,199|33"],
    "Sambalpur": ["sambalpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Sangli": ["sangli","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Saran": ["saran",""],
    "Satara": ["satara","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Satna": ["Satna","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Shahjhanpur": ["Shahjhanpur",""],
    "Shimoga": ["shimoga","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34"],
    "Siddipet": ["Siddipet",""],
    "Sikar": ["sikar",""],
    "Siwan": ["Siwan","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Solan": ["Solan","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Solapur": ["solapur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Sonipat": ["sonipat","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Srikakulam": ["srikakulam",""],
    "Sultanpur": ["Sultanpur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Surat": ["surat","7:Starts at ₹499:40 mins|10:Starts at ₹49:30 mins|13:₹259:30 mins|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|52:Starts at ₹1,319:60 mins|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins"],
    "Suryapet": ["suryapet","5|47"],
    "Thiruvallur": ["thiruvallur",""],
    "Thiruvananthapuram": ["thiruvananthapuram","0|4|5|6:Starts at ₹49:10 mins|8|9:Starts at ₹199:60 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹940:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|50|53|88:Starts at ₹99:20 mins|95|100:Starts at ₹315:30 mins|114:₹99:15 mins|115:₹199:25 mins|116:₹59:10 mins|117:₹89:10 mins|122:Starts at ₹680:60 mins|126:₹109:30 mins|127:₹189:30 mins|128:₹109:20 mins|133:₹100:10 mins|144:Starts at ₹399:60 mins|148:Starts at ₹599:60 mins"],
    "Thrissur": ["Thrissur",""],
    "Tiruchirappalli": ["tiruchirappalli",""],
    "Tirupati": ["tirupati","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Tiruppur": ["tiruppur","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Tumakuru": ["tumakuru","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Udaipur": ["udaipur","0|4|5|8|12:Starts at ₹389:25 mins|15:₹1,849:60 mins|37:₹1,799:60 mins|38:₹1,849:30 mins|39|101|148:Starts at ₹599:60 mins|156:Starts at ₹749:60 mins|169"],
    "Udupi": ["udupi",""],
    "Ujjain": ["ujjain","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Vadodara": ["vadodara","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|41|42|46|48|49|50|51:Starts at ₹499:10 mins|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins|77:Starts at ₹49:30 mins|148:Starts at ₹599:60 mins"],
    "Valsad": ["valsad",""],
    "Varanasi": ["varanasi","1|2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹625:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|51:Starts at ₹499:15 mins|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins|72:Starts at ₹299:15 mins|136|148:Starts at ₹599:60 mins"],
    "Vijayapura": ["Vijayapura","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Vijayawada": ["vijayawada","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|8|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13:₹259:30 mins|14|15|17:Starts at ₹1,096:30 mins|18:₹199:15 mins|19:Starts at ₹89:30 mins|20:Starts at ₹835:60 mins|21:₹3,000:30 mins|22:Starts at ₹1,149:30 mins|23:Starts at ₹129:60 mins|24:₹99:30 mins|25:₹199:25 mins|26:₹199:30 mins|27:₹1,399:5 mins|28:₹599:35 mins|29:₹399:20 mins|30:₹899:20 mins|42|51:Starts at ₹529:10 mins|52:Starts at ₹1,319:60 mins|53|54:₹1,929:40 mins|55:Starts at ₹1,469:60 mins|56:₹1,699:30 mins|57:Starts at ₹1,399:60 mins|58:₹349:15 mins|59:₹459:20 mins|60:₹999:45 mins|61:₹919:40 mins|62:₹919:40 mins|63:₹1,559:20 mins|64:₹669:40 mins|77:Starts at ₹49:30 mins|136|148:Starts at ₹599:60 mins"],
    "Visakhapatnam": ["visakhapatnam","2|3|4|5|6:Starts at ₹49:10 mins|7:Starts at ₹499:40 mins|9:Starts at ₹199:60 mins|10:Starts at ₹49:30 mins|12|13|14|22|42|46|48|50|51:Starts at ₹529:10 mins|52:Starts at ₹1,319:60 mins|66|67:Starts at ₹3,999:45 mins|72:Starts at ₹299:15 mins|74:Starts at ₹599:60 mins|75:Starts at ₹249:60 mins|77:Starts at ₹49:30 mins|78:₹49:35 mins|79:Starts at ₹49:10 mins|80:₹49:30 mins|94:₹549:20 mins|95:Starts at ₹199:60 mins|100:Starts at ₹315:30 mins|108:Starts at ₹3,799|124:₹49:20 mins|129|130:Starts at ₹759:15 mins|136|145:Starts at ₹449:60 mins"],
    "Warangal": ["warangal","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Wardha": ["wardha","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "West Tripura": ["West%20Tripura",""],
    "Y.S.R": ["ysr","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Yavatmal": ["Yavatmal","31:Starts at ₹26,199|32:Starts at ₹22,199|33:Starts at ₹18,699|34:Starts at ₹16,699|35:Starts at ₹15,499|36:Starts at ₹12,999"],
    "Guna": ["guna","5"],
    "Singrauli": ["Singrauli","5"],
    "Imphal": ["Imphal","5"],
    "Garhwa": ["Garhwa","5"],
    "VELLORE": ["vellore",""],
    "Nagercoil": ["nagercoil",""],
    "Jorhat": ["jorhat","5"],
    "Thoothukudi": ["thoothukudi","5"],
    "Surianwan": ["Surianwan",""],
    "Burhanpur": ["burhanpur","5"],
    "Mangaluru": ["mangaluru","5"],
    "Etah": ["etah",""],
    "Kozhikode": ["Kozhikode","146|48"],
    "Rajkot": ["rajkot","0|147|5|17|18|88|114|115|116|117|148|6|19|10|149|150|142|151"],
}
MENUS = {
    "delhi-ncr-professional-cleaning-services": ["Bathroom cleaning",{"Intense cleaning (2 bathroom)":["₹958",""],"Intense cleaning (3 bathroom)":["₹1,377",""],"Intense Bathroom & ceiling fan cleaning (pack of 2)":["₹1,156",""],"Move-in bathroom cleaning":["From ₹629","1 hr 30 mins"],"Intense bathroom cleaning":["From ₹549","60 mins"],"Anti microbial intense bathroom cleaning":["From ₹649",""],"Bathroom exhaust fan cleaning (additional)":["₹89","10 mins"],"Door cleaning (additional)":["₹89","10 mins"],"Mirror cleaning (additional)":["₹59","10 mins"],"Washbasin cleaning (additional)":["₹89","10 mins"],"Ceiling fan cleaning":["From ₹99",""],"Bathroom disinfection":["₹129","15 mins"],"WC cleaning (additional)":["₹99","15 mins"],"Drain Cleaning":["₹59","5 mins"],"Bathroom anti-seepage grout care":["₹399","45 mins"]}],
    "delhi-ncr-professional-home-cleaning": ["Home cleaning",{"Unfurnished apartment - Home deep cleaning":["From ₹3,599","3 hrs"],"Furnished apartment - Home deep cleaning":["From ₹3,899","3 hrs 45 mins"],"Unfurnished bungalow - Home deep cleaning":["From ₹4,799","5 hrs"],"Furnished bungalow - Home deep cleaning":["From ₹5,299","5 hrs 50 mins"],"Partial home cleaning":["From ₹2,548","2 hrs 45 mins"],"Customise: living, bedroom, balcony cleaning combo":["From ₹2,799","2 hrs 15 mins"]}],
    "delhi-ncr-spa-at-home": ["Spa for women",{"Stress relief Swedish massage":["From ₹1,319","60 mins"],"Quick comfort therapy":["₹999",""],"Swedish with foot massage":["₹1,769",""],"Swedish with head & shoulder massage":["₹1,769","1 hr 20 mins"],"Top-to-toe stress relief massage":["₹1,929","1 hr 40 mins"],"Deep tissue massage":["From ₹1,469","60 mins"],"Deep tissue with foot massage":["₹1,898",""],"Back relief massage":["₹929","40 mins"],"Leg relief massage":["₹929","40 mins"],"Full body massage & scrub":["₹1,699","1 hr 30 mins"],"Post natal massage":["From ₹1,369","60 mins"],"Elderly care massage":["From ₹1,399","60 mins"],"Foot massage":["₹549","20 mins"],"Face massage":["₹349","20 mins"],"Head & shoulder massage":["₹459","20 mins"],"Head massage":["₹349","20 mins"],"Scrub":["From ₹499",""],"Stretch therapy":["₹349","15 mins"],"Massage top-up (15 mins)":["₹199","15 mins"],"Hot bed":["₹49",""]}],
    "delhi-ncr-massage-for-men-luxe": ["Massage for men · Luxe",{"Deep tissue healing therapy":["From ₹1,869","60 mins"],"Deep tissue with head, neck, shoulder & foot reflexology":["₹3,197",""],"Sublime Swedish massage":["From ₹1,668","60 mins"],"Abhyanga therapy":["₹2,019","60 mins"],"Sports & post work-out therapy":["From ₹2,069","60 mins"],"Wellness retreat therapy":["₹2,219","1 hr 30 mins"],"Balinese therapy":["₹1,919","60 mins"],"Hot stone therapy":["₹1,919","60 mins"],"Thai massage":["From ₹3,498","2 hrs 30 mins"],"Sleep Therapy":["From ₹1,719","60 mins"],"Foot reflexology":["₹849","30 mins"],"Head, neck & shoulder massage":["₹649","20 mins"],"Head massage":["₹569","20 mins"],"Stretch Therapy":["₹549","15 mins"],"Massage top-up (15 mins)":["₹225","15 mins"],"Hot bed":["₹49",""]}],
    "delhi-ncr-ac-service-repair": ["AC service and repair",{"Foam-jet service (2 ACs)":["₹1,150",""],"Foam-jet service (3 ACs)":["₹1,575",""],"Foam-jet service (4 ACs)":["₹1,900",""],"Foam-jet service (5 ACs)":["₹2,375",""],"Foam-jet AC service":["From ₹625",""]}],
    "delhi-ncr-plumbers": ["Plumbing",{"Combo for tap & mixer":["From ₹129","30 mins"],"Tap repair":["From ₹129",""],"Tap installation/replacement":["From ₹129",""],"Tap accessory installation":["From ₹49",""],"Combo for toilet":["From ₹199","30 mins"],"Jet spray repair/replacement":["From ₹199",""],"Toilet seat cover installation":["₹149","30 mins"],"External flush tank replacement":["₹449","60 mins"],"Flush tank repair":["From ₹199",""],"Toilet repair":["From ₹699",""],"Toilet replacement":["From ₹1,699",""],"Pot Blockage":["From ₹1,299",""],"Shower mixer tap installation":["₹249","60 mins"],"Shower installation":["From ₹129",""],"Shower filter installation":["₹129","30 mins"],"Shower repair":["₹99","30 mins"],"Shower diverter repair":["₹269","60 mins"],"Combo for bath accessories":["From ₹99","30 mins"],"Soap holder installation":["₹99","30 mins"],"Towel holder installation":["From ₹99",""],"Shelf installation":["From ₹99",""],"Wash basin leakage repair":["From ₹199",""],"Wash basin blockage removal":["₹199","30 mins"],"Wash basin installation":["₹479","60 mins"],"Waste Coupling Installation":["From ₹149",""],"Combo for drainage & blockage":["From ₹149","10 mins"],"Drain cover installation":["₹149","20 mins"],"Drain Blockage":["From ₹199",""],"Connection hose installation":["₹129","15 mins"],"Washing machine inlet connection":["₹99","30 mins"],"Water purifier tap point connection":["₹99","30 mins"],"Geyser inlet/outlet connection":["₹199","20 mins"],"Shut-off valve leakage repair":["₹99","30 mins"],"External PVC Pipeline leakage repair":["₹299","1 hr 30 mins"],"Combo for water tank & motor":["From ₹699","2 hrs"],"Overhead water tank installation":["From ₹699",""],"Water tank repair":["From ₹99",""],"Motor installation":["₹449","60 mins"],"Motor air cavity removal":["₹99","30 mins"],"Plumber consultation":["From ₹49",""]}],
    "delhi-ncr-electricians": ["Electrical",{"Combo for switches & sockets":["From ₹89","30 mins"],"Switch replace/install":["From ₹89",""],"Socket replace/install":["From ₹89",""],"Full switchboard repair/replace":["From ₹149",""],"External switchbox installation":["From ₹199",""],"Fan regulator replace/install":["From ₹89",""],"Plug replacement":["From ₹89",""],"Combo for fans":["From ₹278","55 mins"],"Fan repair":["From ₹149",""],"Regular ceiling fan replace/install":["From ₹99",""],"Smart/BLDC ceiling fan replace/install":["From ₹129",""],"Decorative fan replace/install":["From ₹129",""],"Wall fan replace/install":["From ₹99",""],"Exhaust fan replace/install":["From ₹99",""],"Combo for lights":["From ₹99","30 mins"],"Tube light replace/install":["From ₹99",""],"Ceiling lights replace/install":["From ₹149",""],"Bulb & holder replace/install":["From ₹79",""],"Wall mounted lights replace/install":["From ₹129",""],"Outdoor lights replace/install":["From ₹99",""],"Hanging lights replace/install":["From ₹199",""],"Chandelier replace/install":["From ₹799",""],"External with clips (per 5m)":["₹129","30 mins"],"External with casing (per 5m)":["₹249","30 mins"],"Internal (per 5m)":["₹269","15 mins"],"MCB switch replace/install":["From ₹169",""],"Main board replace/install":["From ₹279",""],"Submeter installation":["₹299","60 mins"],"Inverter check-up/service/install/uninstall":["From ₹189",""],"Stabiliser installation":["₹179","45 mins"],"Doorbell replace/install":["From ₹99",""],"Video door phone (without display)":["From ₹599",""],"Video door phone (with display)":["From ₹749",""],"Wireless CCTV install/uninstall":["₹329","30 mins"],"TV installation":["From ₹399",""],"TV uninstallation":["From ₹349",""],"TV socket installation":["₹89","30 mins"],"Sound bar installation":["From ₹199",""],"Home theatre installation":["From ₹249",""],"Electrician consultation":["₹49","35 mins"]}],
    "delhi-ncr-pest-control": ["Pest control",{"Kitchen/Bathroom pest control (includes utensil removal)":["From ₹1,399","1 hr 30 mins"],"Kitchen/Bathroom pest control (Excludes utensil removal)":["From ₹1,099","60 mins"],"Apartment pest control (includes utensil removal)":["From ₹1,949","1 hr 30 mins"],"Apartment pest control (excludes utensil removal)":["From ₹1,649","60 mins"],"Bungalow pest control (includes utensil removal)":["From ₹5,400","2 hrs 10 mins"],"Bungalow Pest control (excludes utensil removal)":["From ₹5,100","1 hr 40 mins"]}],
    "delhi-ncr-foot-massage-for-men": ["Massage for men",{"Quick comfort therapy":["₹999","45 mins"],"Deep tissue pain relief massage":["From ₹1,577","60 mins"],"Deep tissue with head/neck/shoulder":["₹1,999",""],"Back relief massage":["₹919","40 mins"],"Leg relief massage":["₹919","40 mins"],"Holistic de-stress massage":["₹1,559","1 hr 20 mins"],"Swedish stress relief massage":["From ₹1,348","60 mins"],"Top to Toe Relaxation":["From ₹1,979","1 hr 40 mins"],"Sports recovery massage":["From ₹1,369","60 mins"],"Foot massage":["₹569","25 mins"],"Head, neck & shoulder massage":["₹669","40 mins"],"Head massage":["₹359","20 mins"],"Stretch therapy":["₹349","15 mins"],"Massage top-up (15 mins)":["₹199","15 mins"],"Hot bed":["₹49",""]}],
    "delhi-ncr-salon-at-home": ["Salon for women",{"Wedding glow facials by O3+":["From ₹1,999",""],"Matcha detox ritual":["₹1,499","60 mins"],"Korean Glow facial":["₹1,399","1 hr 20 mins"],"Candle spa pedicure":["From ₹1,319",""],"Wedding glow-up package":["₹4,474",""],"Make your own package":["₹3,667",""],"Wax & glow":["₹2,486",""],"Monthly maintenance package":["₹2,074",""],"Spatula waxing (Full arms, legs & underarms)":["From ₹699",""],"Roll-on waxing (Full arms, legs & underarms)":["From ₹899",""],"Brazilian stripless bikini waxing":["₹1,299",""],"Full arms & underarms waxing":["From ₹349",""],"Butt waxing":["From ₹299",""],"Full legs waxing":["From ₹399",""],"Half legs waxing":["From ₹259",""],"Back waxing":["From ₹499",""],"Stomach waxing":["From ₹319",""],"Bikini waxing":["From ₹949",""],"Bikini line waxing":["From ₹249",""],"Underarms waxing":["From ₹69",""],"Full body waxing":["From ₹1,419",""],"Threading":["From ₹49",""],"Peel-off face waxing":["From ₹89",""],"Niacinamide depigment derma facial":["₹1,599","1 hr 25 mins"],"Salicylic acne clarifying derma facial":["₹1,799","1 hr 25 mins"],"Retinol anti-ageing facial":["₹1,999","1 hr 25 mins"],"Ceramides hydration derma facial":["₹1,699","1 hr 15 mins"],"Cherry blossom glow ritual":["₹1,549","60 mins"],"Korean Glass hydration facial":["₹1,749","1 hr 20 mins"],"Korean Plant-peptide brightening facial":["₹1,849","1 hr 30 mins"],"Aroma Magic instant glow facial":["₹999","1 hr 5 mins"],"O3+ shine & glow facial":["₹1,749","1 hr 20 mins"],"Sara Lightening glow facial":["₹1,129","1 hr 20 mins"],"O3+ Power brightening facial":["₹2,059","1 hr 25 mins"],"Kumkumadi ubtan hydration facial":["₹1,299","1 hr 20 mins"],"Firming Wine glow facial":["₹1,249","1 hr 15 mins"],"Power glow cleanup":["₹699","50 mins"],"Anti tan brightening cleanup O3 / Kanpeki":["₹929","45 mins"],"Sara fruit cleanup":["₹729","45 mins"],"Essential mani-pedi combo":["From ₹1,359",""],"Candle spa manicure":["₹1,069","60 mins"],"British rose manicure":["₹709","45 mins"],"Cut, file & polish (hands)":["₹199","15 mins"],"Crystal rose pedicure":["From ₹759",""],"Cut, file & polish (feet)":["₹249","15 mins"],"Hair colour/mehendi (only application)":["From ₹299",""],"Bleach":["From ₹349",""],"Detan":["From ₹399",""],"Head massage":["From ₹249",""],"Foot massage":["From ₹249",""]}],
    "delhi-ncr-professional-sofa-cleaning": ["Sofa and furniture cleaning",{"Sofa stain protection coating":["From ₹1,199","45 mins"],"Recliner stain protection coating":["From ₹749","50 mins"],"Fabric sofa cleaning":["From ₹399","45 mins"],"Leather sofa cleaning & polishing":["From ₹399","45 mins"],"Carpet cleaning":["From ₹399","45 mins"],"Sofa cum bed":["From ₹399","40 mins"],"Curtain refresh":["From ₹200",""],"Sofa, windows & cobweb cleaning":["From ₹742",""],"Bedroom essential cleaning":["From ₹799","2 hrs 30 mins"],"Mattress cleaning":["From ₹399","25 mins"],"Bed cleaning":["From ₹449","40 mins"],"Fabric headboard":["₹249","25 mins"],"Dining table & chairs cleaning":["From ₹499",""],"Ottoman":["₹119","15 mins"],"Showcase/ cabinet":["₹199","20 mins"],"Sofa center table":["₹199","30 mins"],"Study table & chair":["₹249","30 mins"],"Recliner/ lounge chair":["From ₹249",""],"Windows (without grill) & glass doors cleaning":["From ₹449","55 mins"],"Windows (with grills) & glass doors cleaning":["From ₹599","1 hr 20 mins"],"Mirror cleaning":["₹49","15 mins"],"Fan cleaning":["₹99","10 mins"],"Shoe Cleaning":["From ₹199",""]}],
    "delhi-ncr-ro-repair": ["Water purifier",{"Repair check-up":["₹299",""],"Filter check-up":["₹299",""],"Complete filter replacement":["₹4199",""],"Wall-mounted RO installation":["₹549",""],"Under the counter RO installation":["₹699",""],"RO Uninstallation":["₹499",""]}],
    "delhi-ncr-geyser-reapir": ["Geyser",{"Geyser repair":["From ₹249",""],"Geyser service":["From ₹599",""],"Geyser installation":["₹499","60 mins"],"Geyser uninstallation":["₹399","40 mins"]}],
    "delhi-ncr-tv-repair": ["Television",{"TV check-up":["From ₹249",""],"TV installation":["From ₹419",""],"TV uninstallation":["From ₹369",""]}],
    "delhi-ncr-bed-bugs-control": ["Ant and bed bug control",{"Bed bugs control":["From ₹1,899",""],"Apartment ant control (with utensil removal)":["From ₹1,849",""],"Apartment ant control (without utensil removal)":["From ₹1,549",""],"Bungalow ant control (with utensil removal)":["From ₹2,398",""],"Bungalow ant control (without utensil removal)":["From ₹2,097",""],"Ant control – kitchen/bathroom (with utensil removal)":["From ₹1,249",""],"Ant control – kitchen/bathroom (without utensil removal)":["From ₹998",""]}],
    "delhi-ncr-painting-shp-sku-survey": ["Painting and waterproofing",{"At home consultation":["₹49","60 mins"],"Home Painting Consultation":["₹49","60 mins"],"Waterproofing consultation":["₹49","60 mins"]}],
    "delhi-insta-help": ["InstaHelp",{"InstaHelp by UC":["From ₹49",""],"Super saver pack":["From ₹69",""],"InstaHelp by UC (Gold)":["From ₹69",""],"InstaHelp by UC (Laundry)":["From ₹69",""]}],
    "delhi-ncr-chimney-and-hob-repair": ["Chimney",{"Deep chimney & stove service":["From ₹1,498",""],"Chimney check-up":["From ₹160",""],"Deep chimney service":["From ₹1,319","1 hr 45 mins"],"Chimney installation":["From ₹629",""],"Chimney uninstallation":["From ₹489",""],"Beyond chimney installation":["From ₹739",""]}],
    "delhi-ncr-mfm-ayurveda": ["Ayurvedic massage for men",{"Abhyangam neck to toe stress relief massage":["₹949","40 mins"],"Abhyangam full body stress relief massage":["From ₹1,329","60 mins"],"Abhyangam with foot massage":["₹1,719",""],"Vedic signature full body pain relief massage":["From ₹1,429","60 mins"],"Potli deep cleanse massage":["From ₹1,709","60 mins"],"Paada abhyanga relaxing foot massage":["₹499","20 mins"],"Shiro abhyanga head, neck & shoulder massage":["₹599","30 mins"],"Ayurvedic head massage":["₹399","20 mins"],"Stretch therapy":["₹379","15 mins"],"Massage top-up (15 mins)":["₹199","15 mins"],"Hot bed":["₹49",""]}],
    "hyderabad-salon-nails": ["Nail Studio",{"Gel polish - both hands":["From ₹599",""],"Gel polish - feet":["From ₹599",""],"Nail extensions - both hands":["From ₹1,399",""],"Nail extensions - feet":["From ₹1,399",""],"Nail overlays - both hands":["From ₹1,399",""],"Nail overlays - feet":["From ₹1,399",""],"Advance manicure":["₹999","1 hr 15 mins"],"Gel polish removal":["From ₹249",""],"Gel extensions/overlays removal":["From ₹499",""],"Extensions refill":["From ₹999",""],"Extension repair (per tip)":["₹99","15 mins"],"Gel Polish & Gel Polish Removal":["From ₹749",""],"Gel Nail Extensions & Extensions Removal":["From ₹1,699",""],"Make Your Own Package - Gel Polish":["₹823",""],"Make Your Own Package - Gel Extensions":["₹1,848",""]}],
    "delhi-ncr-carpenters": ["Carpentry",{"Combo for wooden door":["From ₹999","2 hrs 30 mins"],"New door installation":["From ₹999",""],"Door repair":["From ₹99",""],"Door locks & latches repair":["From ₹99",""],"Door lock replace/install":["From ₹129",""],"Door hinges repair/replacement":["From ₹199",""],"Door accessories & mesh installation":["From ₹129",""],"Combo for cupboard & drawer":["From ₹149","40 mins"],"Cupboard repair & installation":["From ₹89",""],"Cupboard & drawer locks":["From ₹79",""],"Drawer repair & installation":["From ₹89",""],"Combo for decor installation":["From ₹79","10 mins"],"Décor installation (Small)":["From ₹79",""],"Décor installation (Large)":["From ₹129",""],"Mirror installation":["From ₹149",""],"Ceiling Hook/Fastener Installation":["₹99","20 mins"],"Combo for shelves & cabinets":["From ₹99","15 mins"],"Shelf installation":["From ₹99",""],"Wall cabinet assembly & installation":["From ₹199",""],"Bathroom mirror cabinet installation":["From ₹499",""],"Combo for door locks":["From ₹99","10 mins"],"Combo for hinges & channels":["From ₹149","40 mins"],"Hinge repair & replacement":["From ₹149",""],"Channel repair & replacement":["From ₹199",""],"Combo for curtains & windows":["From ₹49","10 mins"],"Curtain rod installation":["From ₹199","20 mins"],"Mosquito net installation":["From ₹149",""],"Blinds fitting inspection & measurement":["From ₹49",""],"Window accessories":["From ₹99",""],"Window AC frame install/ uninstall":["From ₹99",""],"Window misalignment/ jam repair":["From ₹149",""],"Combo for furniture repair":["From ₹199","20 mins"],"Wooden bed repair":["From ₹199",""],"Wooden chair repair":["From ₹99",""],"Wooden table repair":["From ₹49",""],"Wooden sofa repair":["From ₹79",""],"Plastic buffer installation":["From ₹49",""],"Table/chair wheel fitting":["₹119","15 mins"],"Single bed assembly":["From ₹449",""],"Double bed assembly":["From ₹599",""],"Hydraulic bed assembly":["From ₹1,299",""],"Study table assembly":["From ₹449",""],"Coffee table assembly":["From ₹269",""],"Cabinet assembly":["From ₹499",""],"Shelving unit assembly & installation":["From ₹199",""],"Mandir assembly & installation":["₹199","20 mins"],"Double door wardrobe assembly":["₹849","2 hrs"],"Three door wardrobe assembly":["₹949","2 hrs 30 mins"],"Office chair assembly":["From ₹249",""],"Book shelf/bookcase assembly & installation":["From ₹249",""],"Cot assembly":["₹399","30 mins"],"Single door wardrobe assembly":["₹599","2 hrs"],"Four door wardrobe assembly":["₹1,049","3 hrs"],"Shoe rack assembly":["From ₹199",""],"Standing table assembly":["₹999","2 hrs 30 mins"],"Shoe cabinet assembly":["From ₹299",""]}],
    "delhi-ncr-women-hair-services": ["Hair studio for women",{"Haircut & spa":["₹1,648",""],"Hair spa & style":["₹1,498",""],"Haircut & styling":["₹648",""],"Wedding-ready group hairstyling":["From ₹1,199",""],"Hair trim & styling":["₹598",""],"Hair trim & spa":["₹1,548",""],"Haircut & color":["₹2,697",""],"Haircut & botox/keratin":["₹5,248",""],"Straight & smooth blow-dry":["₹399","45 mins"],"In curl/out curl blow-dry":["₹399","45 mins"],"Advanced buns":["From ₹1,000",""],"Hair straightening":["₹549","45 mins"],"Curls & waves":["₹549","60 mins"],"Haircut for women":["₹549","45 mins"],"Haircut for girls":["₹649","45 mins"],"Haircut for mom & daughter":["₹949",""],"Hair trim":["₹449","20 mins"],"Hair trim for mom & daughter":["₹849",""],"L'Oreal hair spa":["₹1,299","60 mins"],"Keratin hair spa":["₹1,299","60 mins"],"Ayurvedic strengthening hair spa":["₹1,299","60 mins"],"L'Oréal hair repair mask":["₹649","40 mins"],"Head massage":["₹349","20 mins"],"Hair keratin":["From ₹3,999",""],"Hair botox":["₹5,499","3 hrs"],"Hair colour (application only)":["From ₹399",""],"L'Oréal Inoa root touch-up":["From ₹1,499",""],"L'Oréal Majirel root touch-up":["From ₹1,299",""],"L'Oréal Inoa global color":["From ₹2,699",""],"L'Oréal Majirel global colour":["From ₹2,399",""],"Scalp toppers":["From ₹6,499","60 mins"],"L'Oréal balayage/ombre color":["From ₹3,899",""],"Loreal Hair Highlights":["From ₹3,499",""],"L'Oréal Inoa shades":["From ₹2,999",""],"L'Oréal Majirel shades":["From ₹2,599",""]}],
    "delhi-ncr-mens-grooming": ["Salon for men",{"Grooming essentials":["₹512",""],"Haircut & color":["₹503",""],"Make your own package":["₹1,386",""],"Hair & care":["₹728",""],"Haircut & massage":["₹368","40 mins"],"Haircut for men":["₹259","30 mins"],"Haircut for boys":["₹259","30 mins"],"Clean shave":["₹199","20 mins"],"Beard trimming & styling":["₹199","25 mins"],"Beard color (with product)":["₹199","30 mins"],"Face & neck detan":["₹399","20 mins"],"Hands detan":["₹399","30 mins"],"Skin brightening facial":["₹1,399","1 hr 5 mins"],"Skin hydrating facial":["₹1,399","1 hr 5 mins"],"Office-ready cleanup":["₹699","35 mins"],"Oil-free vacation cleanup":["₹699","35 mins"],"Charcoal de-toxifying cleanup":["₹599","35 mins"],"Nose blackhead removal":["₹399","20 mins"],"Chocolate & vanilla sole rejuvenating pedicure":["₹899",""],"Brightening lemon deep cleanse pedicure":["₹799","60 mins"],"Brightening lemon express pedicure":["₹549","35 mins"],"Foot & calf massage":["₹199","10 mins"],"Express manicure":["₹499","30 mins"],"Nail cut & file (hands)":["₹99","10 mins"],"Nail cut & file (feet)":["₹99","10 mins"],"Hair color (only application)":["₹199","30 mins"],"Garnier hair color":["From ₹299",""],"L'Oreal matrix hair color":["From ₹449",""],"Head massage":["From ₹121","10 mins"],"Hair Strengthening Head Massage":["From ₹148",""],"Head, neck & shoulder massage":["₹299","30 mins"],"Hydrating face massage (10 mins)":["₹149","10 mins"],"Neck & shoulder massage":["₹199","20 mins"]}],
    "delhi-ncr-professional-kitchen-cleaning": ["Kitchen cleaning",{"Regular chimney & stove cleaning":["From ₹548","1 hr 25 mins"],"Kitchen fan & window cleaning":["₹499",""],"Cabinets, tiles & sink cleaning":["From ₹649","1 hr 45 mins"],"Regular chimney cleaning":["From ₹399","45 mins"],"Complete kitchen cleaning":["From ₹999","2 hrs 30 mins"],"Complete Kitchen with disinfection":["From ₹1,159","2 hrs 45 mins"],"Fridge cleaning":["From ₹399",""],"Microwave cleaning":["₹199","15 mins"],"Gas stove cleaning":["From ₹99",""],"Appliance cleaning package":["From ₹896",""],"Air fryer cleaning":["₹199","30 mins"],"OTG cleaning":["₹399","50 mins"],"Sandwich Maker/Griller cleaning":["₹99","15 mins"],"Tiles & slabs cleaning":["₹299","45 mins"],"Cabinets/Trolleys cleaning":["From ₹299",""],"Ceiling fan cleaning":["₹99","15 mins"],"Exhaust fan cleaning":["₹99","20 mins"],"Sink & under the sink":["₹129","20 mins"],"Kitchen window cleaning":["₹399","30 mins"]}],
    "delhi-ncr-washing-machine-repair": ["Washing machine",{"Washing machine jet service":["From ₹1,199","1 hr 30 mins"],"Washing machine check-up":["From ₹199","60 mins"],"Washing machine installation":["From ₹399",""]}],
    "delhi-ncr-microwave-repair": ["Microwave",{"Not heating":["₹199",""],"Not working":["₹199",""],"Unknown issue":["₹199",""],"Buttons not working":["₹199",""],"Noise issue":["₹199",""]}],
    "delhi-ncr-gas-stove-repair": ["Gas stove and hob",{"Gas stove steam service":["From ₹399",""],"Hob steam service":["From ₹549",""],"Gas stove check-up":["₹160","45 mins"],"Hob check-up":["From ₹160",""]}],
    "delhi-ncr-air-purifier": ["Air purifier",{"Air purifier filter cleaning":["₹399","30 mins"],"Air purifier filter & parts cleaning":["₹799","1 hr 15 mins"]}],
    "delhi-ncr-laptop-repair": ["Laptop and desktop",{"Laptop/Desktop service":["From ₹599",""],"System upgrade consultation":["From ₹199",""],"Component Installation":["From ₹600",""],"Laptop check-up":["From ₹199","45 mins"]}],
    "delhi-ncr-spa-ayurveda": ["Ayurvedic spa",{"Abhyangam neck-to-toe stress relief massage":["₹899","40 mins"],"Abhyangam full body stress relief massage":["From ₹1,329","60 mins"],"Abhyangam with foot massage":["₹1,729",""],"Vedic signature massage":["From ₹1,489","60 mins"],"Vedic signature with head massage":["₹1,788",""],"Potli deep cleanse massage":["From ₹1,649","60 mins"],"Paada abhyanga relaxing foot massage":["₹499","20 mins"],"Shiro abhyanga head, neck & shoulder massage":["₹698","30 mins"],"Kumkumadi brightening face massage":["₹399","20 mins"],"Bhringadi head massage":["₹399","20 mins"],"Warm potli massage":["From ₹499",""],"Stretch therapy":["₹379","15 mins"],"Massage top-up (15 mins)":["₹199","15 mins"],"Hot bed":["₹49",""]}],
}

ALIASES = {
    "sofa": "couch", "instahelp": "housekeeping maid utensils sweeping mopping dishes househelp bartan jhadu pocha bai domestic helper",
    "electrician": "electrical bijli", "plumber": "plumbing nal", "carpenter": "carpentry woodwork",
    "threading": "eyebrow eyebrows brows", "ac": "airconditioner", "water purifier": "ro",
    "refrigerator": "fridge freezer", "laptop": "computer desktop", "washing machine": "washer",
    "massage": "malish spa", "cleaning": "clean safai", "television": "tv", "tv": "television",
    "geyser": "water heater", "haircut": "hair cut barber", "hair colour": "dye color", "nail": "nails",
    "ayurveda": "ayurvedic abhyanga", "pest": "cockroach insects", "bathroom": "toilet washroom",
    "wall panels": "panel panelling", "wall makeover": "panels", "gas stove": "hob cooktop",
    "deep cleaning": "house home", "repair": "fix", "check-up": "repair fix diagnosis",
}
def words(s):
    s = re.sub(r"\bair condition(?:er|ing)\b", "ac", s.lower())
    return {w[:-1] if len(w)>4 and w.endswith("s") else w for w in re.findall(r"[a-z0-9]+",s)
            if w not in "i my me need a an and or for the in with to at please is are of want book by can you get not working".split()}

def group(name):
    for pattern, title in [
        ("instahelp","InstaHelp"), ("native","Native products"), ("pest|cockroach|termite|bed bug","Pest control"),
        ("clean|dusting|ottoman","Cleaning"), ("paint|panel|makeover|waterproof","Painting & interiors"),
        ("drainage|plumb|carpent|electri|tap |flush|socket|fan |fan$|switch|shelf|door|furniture|assembly|drill|installation|bulb|decor|décor","Home repairs"),
        ("machine|purifier|ac |geyser|tv |laptop|chimney|stove|appliance|gas refill|hob |refrigerator|microwave","Appliances"),
    ]:
        if re.search(pattern,name.lower()):
            return title
    return "Other services" if name=="At home consultation" else "Salon & wellness"

def inventory(city):
    slug, encoded = CITIES[city]
    seen=set()
    for page,(category,items) in MENUS.items():
        if city != ("Hyderabad" if page.startswith("hyderabad-") else "Delhi NCR"):
            continue
        for name,(price,time) in items.items():
            seen.add(name.lower())
            yield (category,name,price,time,page)
    for line in encoded.split("|"):
        if not line:
            continue
        i,price,time=(line.split(":")+["",""])[:3]
        name=LABELS[int(i)]
        if not name or name.lower() in seen:
            continue
        seen.add(name.lower())
        yield (group(name),name,price,time,slug)

def upper_body_search(query):
    return bool(re.search(r"\bupper[\s-]*body\b", query, re.I) and re.search(r"\b(?:massage|malish|spa)\b", query, re.I))

def upper_body_listing(name):
    return bool(re.search(r"\b(?:shoulders?|neck|back)\b", name, re.I) and "massage" in name.lower())

def matches(city,query="",category="All categories"):
    query=normalize(query)
    q=words(query)
    if query.strip() and not q:
        return []
    ranked=[]
    for row in inventory(city):
        cat,name=row[:2]
        if category!="All categories" and cat!=category:
            continue
        if upper_body_search(query):
            if upper_body_listing(name):
                ranked.append((1,row))
            continue
        phrase=(cat+" "+name).lower()
        tokens=words(phrase)
        for key,extra in ALIASES.items():
            if re.search(r"\b"+key+r"\b",phrase):
                tokens.update(words(extra))
        if "extension" in q and "nail" in q and "extension" not in tokens:
            continue
        if "repair" in q and cat=="Native products":
            continue
        common=q & tokens
        if q and (not common or (len(q)>1 and common <= {"service","repair","installation","clean","cleaning","home","fix","men","women","help","spa","salon","appliance","check","up"} and q-tokens)):
            continue
        score=10*len(common)+3*len(q & words(name))+int(bool(row[2]))+20*(bool(q) and q==words(name))
        ranked.append((score,row))
    return [r for _,r in sorted(ranked,key=lambda x:-x[0])]

def listing(st,row,city):
    cat,name,price,time,slug=row
    with st.container(border=True):
        st.caption(city+" · "+cat)
        st.markdown(f'<div class="mc-body"><h3>{escape(name)}</h3></div>',unsafe_allow_html=True)
        if price or time:
            st.write(" · ".join(x for x in [price,time] if x))
        if not price or not time:
            st.caption("Check "+("price and duration" if not price and not time else "duration" if price else "price")+" on Urban Company.")
        st.link_button("View "+(city+" services" if slug==CITIES[city][0] else cat),ROOT+slug,use_container_width=True)

def browse(st,city,query="",key="directory"):
    items=list(inventory(city))
    st.caption("Public listings for "+city+". Confirm your address, current charges, package details and available times on Urban Company.")
    if query:
        results=matches(city,query)
        if results:
            st.markdown("#### Related listings in "+city)
            for row in results[:6]:
                listing(st,row,city)
            if len(results)>6:
                st.caption("Showing six matches. Browse the full local list below.")
        else:
            st.info("No confirmed local match in the saved listings. Try the official city page with your exact address.")
    if not items:
        st.info("This location is in the public directory. A local menu could not be verified.")
    else:
        with st.expander(f"Browse {len(items)} listings in {city}",expanded=not bool(query)):
            cats=sorted({r[0] for r in items})
            cat=st.selectbox("Service category",["All categories"]+cats,key=key+"_group_"+city)
            rows=[r for r in items if cat=="All categories" or r[0]==cat]
            row=st.selectbox("Search or choose a listing",rows,format_func=lambda r:r[1]+" · "+r[0],index=None,key=key+"_item_"+city+cat)
            if row:
                listing(st,row,city)
            else:
                st.caption(" · ".join(r[1] for r in rows[:12]))
    st.link_button("Check your address in "+city,ROOT+CITIES[city][0],type="primary",use_container_width=True)
    st.link_button("Open Urban Company India",ROOT)

def national(st):
    st.markdown("## Explore services across India")
    st.caption("Search public service and product listings. Choose a location to see its published price and source. Coverage varies by address.")
    index = {}
    for city in sorted(CITIES):
        for row in inventory(city):
            index.setdefault(row[1].casefold(), {}).setdefault(city, []).append(row)
    search = st.text_input("Find a service anywhere in India", placeholder="Try laptop, nail extensions or InstaHelp", max_chars=100)
    search = clarify(st,search,"national")
    if search is None:
        return
    names = sorted(index)
    if search.strip():
        terms = words(search)
        if upper_body_search(search):
            names = [name for name in names if upper_body_listing(name)]
            st.caption("Related back, neck and shoulder services. Check the areas covered before selecting.")
        else:
            direct = [name for name in names if terms and terms <= words(name)]
            if direct:
                names = direct
            else:
                related = {}
                for name in names:
                    tokens = words(name)
                    for key, extra in ALIASES.items():
                        if re.search(r"\b"+key+r"\b",name):
                            tokens.update(words(extra))
                    shared = terms & tokens
                    if shared - {"repair","service","cleaning","installation","fix","for","home","body"}:
                        related[name] = len(shared)
                names = sorted(related,key=related.get,reverse=True)
                if names:
                    st.caption("Related listings. Check that the package covers your request.")
    if not names:
        st.info("Try fewer words or choose a local directory above.")
        st.link_button("Search Urban Company", ROOT)
        return
    label = lambda name: next(iter(index[name].values()))[0][1]
    item = st.selectbox(f"{len(names)} matching listing names", names, format_func=label, index=0 if search.strip() else None, placeholder="Choose a listing")
    if item:
        areas = index[item]
        area = st.selectbox("Locations showing this listing", list(areas))
        for row in areas[area]:
            listing(st, row, area)
        st.caption("Other areas may also offer this service. These are the public listings captured in this directory.")
