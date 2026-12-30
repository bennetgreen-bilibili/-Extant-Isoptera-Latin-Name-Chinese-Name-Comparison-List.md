---
layout: default
title: Kiến trúc tổ và cơ chế phòng vệ của mối
description: "Giới thiệu ba kiểu sống làm tổ của mối, cơ chế xây dựng tự tổ chức theo dấu vết (stigmergy), phổ toàn diện các dạng tổ và mạng lưới đa tổ, thông gió kiểu phổi và cân bằng vi khí hậu ở ụ mối, cùng phòng vệ cơ học của mối lính, phòng vệ hóa học tuyến trán, tự nổ hy sinh và phối hợp báo động tập đoàn."
lang: vi
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [mối, kiến trúc tổ, ụ mối, thông gió, mối lính, phòng vệ hóa học, phòng vệ cơ học, tự tổ chức]
permalink: /vi/basics/nests-defense/
---

# Kiến thức cơ bản về mối: Kiến trúc tổ và cơ chế phòng vệ

<p class="muted">← Quay lại <a href="{{ site.base_url }}/vi/basics/">Mục lục kiến thức cơ bản</a>.</p>

> Nhờ sự hợp tác tập thể không có chỉ huy trung tâm, mối (Blattodea: Isoptera) kiến tạo nên những cấu trúc tổ đa dạng từ đường hầm đơn giản trong gỗ đến các ụ đất cao nhiều mét trên mặt đất, đồng thời tiến hóa hệ thống phòng vệ đa tầng gồm hàng rào vật lý, truyền tin báo động, đòn đánh cơ học, phun hóa chất và tự vỡ thành cơ thể hy sinh. Độ kín vật lý, khả năng điều hòa vi khí hậu của tổ và sự phân công phòng vệ giữa mối lính với mối thợ gắn kết chặt chẽ, duy trì các tập đoàn xã hội bậc cao gồm hàng nghìn đến hàng triệu cá thể.

<ul class="basics-toc">
  <li><a href="#sec-1">1. Ba kiểu sống làm tổ</a></li>
  <li><a href="#sec-2">2. Cơ chế xây dựng tự tổ chức và vật liệu xây tổ</a></li>
  <li><a href="#sec-3">3. Phổ toàn diện các dạng tổ, phân vùng chức năng nội tổ và mạng lưới đa tổ</a></li>
  <li><a href="#sec-4">4. Vi khí hậu ụ mối, cơ chế thông gió và sửa chữa động</a></li>
  <li><a href="#sec-5">5. Phân hóa hình thái mối lính và phòng vệ cơ học</a></li>
  <li><a href="#sec-6">6. Phòng vệ hóa học, tiến hóa tuyến tiết và phòng vệ tự nổ hy sinh</a></li>
  <li><a href="#sec-7">7. Phối hợp phòng vệ tập đoàn, truyền tin báo động và đánh đổi đầu tư phòng vệ</a></li>
  <li><a href="#sec-8">8. Tài liệu tham khảo</a></li>
</ul>

## 1. Ba kiểu sống làm tổ {#sec-1}

Nhà sinh thái học Nhật Bản Takuya Abe (1987) căn cứ vào mối quan hệ không gian giữa nơi làm tổ và nơi kiếm ăn đã chia mối thành ba kiểu sống làm tổ: **kiểu một khối** (*one-piece type*), **kiểu trung gian** (*intermediate type*) và **kiểu tách khối** (*separate-piece type*). Khung phân loại này khái quát gradient tiến hóa sinh thái làm tổ của mối và tương ứng chặt chẽ với quy mô tập đoàn, sự phân hóa đẳng cấp lao động và nguy cơ ký sinh xã hội<sup>[13,14]</sup>.

| Kiểu sống | Tên tiếng Anh | Quan hệ tổ – thức ăn | Kiếm ăn ngoài tổ | Quy mô & tuổi thọ tập đoàn | Đặc điểm đẳng cấp lao động | Họ / chi đại diện |
| --- | --- | --- | --- | --- | --- | --- |
| Kiểu một khối | One-piece | Tổ và thức ăn hợp nhất; sống và ăn suốt đời bên trong cùng một khối gỗ | Không | Nhỏ (vài trăm đến vài nghìn cá thể), kết thúc khi khối gỗ cạn kiệt | Không có mối thợ thật cố định; mối thợ giả (*pseudergates*) có tính dẻo phát triển cao đảm nhận lao động | Đa số Kalotermitidae, Archotermopsidae, Hodotermopsidae, Stolotermitidae |
| Kiểu trung gian | Intermediate | Làm tổ trong một khối gỗ nhưng mở rộng đường hầm hoặc lớp đất che sang các khối gỗ lân cận | Kiếm ăn cục bộ cự ly ngắn | Trung bình, có thể duy trì qua nhiều khối gỗ | Thường có dòng mối thợ phân hóa sớm hoặc bán cố định; một số nhóm giữ tính dẻo phát triển | Một số Heterotermitidae (một vài loài *Reticulitermes*), Psammotermitidae (như *Prorhinotermes*) (hai họ truyền thống xếp trong Rhinotermitidae) |
| Kiểu tách khối | Separate-piece | Xây dựng tổ trung tâm cố định có cấu trúc chặt chẽ (tổ ngầm, ụ mối hoặc tổ trên cây) tách biệt hoàn toàn với nguồn thức ăn | Kiếm ăn có hệ thống đường dài | Khổng lồ (hàng chục nghìn đến hàng triệu cá thể), tuổi thọ từ hơn mười năm đến vài thập kỷ | Có đẳng cấp mối thợ thật (*true workers*) bất thụ vĩnh viễn, tách sớm khỏi dòng sinh sản có cánh | Mastotermitidae, Hodotermitidae, đa số Heterotermitidae (như *Coptotermes*), một phần Rhinotermitidae *s.s.* và hầu như toàn bộ Termitidae |

Xét về tiến hóa, kiểu một khối gần nhất với ổ sinh thái tổ tiên gián ăn gỗ (*Cryptocercus*). Quá trình tiến hóa sang kiểu trung gian và tách khối thúc đẩy sự xuất hiện của đường hầm bùn kín, tổ cố định cỡ lớn và đẳng cấp mối thợ thật bất thuận nghịch<sup>[14]</sup>. Khung phân loại của Abe (1987) mô tả một gradient liên tục có một số ngoại lệ ranh giới: chi cơ sở nhất *Mastotermes* đã kiếm ăn tách khối; *Prorhinotermes* (Psammotermitidae) ở trạng thái chuyển tiếp giữa một khối và trung gian; dù Kalotermitidae chủ yếu thuộc kiểu một khối bao gồm gỗ khô, gỗ ẩm và thân cây chết, đa số *Neotermes* và *Glyptotermes* sống trong gỗ chết/gỗ ẩm hoặc phần chết của cây sống, chỉ vài loài xâm nhập mô cây sống và rất ít loài (như *Paraneotermes*) đào đất sa mạc tìm gỗ vùi và rễ cây. Ngoài ra, kiếm ăn ngoài tổ làm tăng mạnh nguy cơ ký sinh xã hội: khoảng 99,6% loài bọ cánh cứng cộc sống cùng mối (*termitophilous rove beetles*) gắn với mối kiểu tách khối/trung gian, chỉ 0,4% gặp ở mối một khối khép kín<sup>[13]</sup>.

## 2. Cơ chế xây dựng tự tổ chức và vật liệu xây tổ {#sec-2}

### 1. Phối hợp qua dấu vết (*Stigmergy*) và phản hồi môi trường đa phương thức

Kích thước vĩ mô của tổ mối thường vượt chiều dài cơ thể một con mối thợ hàng trăm lần mà không hề có “kiến trúc sư trưởng” nắm bản vẽ tổng thể. Khi quan sát quá trình sửa tổ ở *Macrotermes* và *Cubitermes* châu Phi, nhà động vật học Pháp Grassé (1959) lần đầu đề xuất giả thuyết **phối hợp qua dấu vết (*stigmergy*)**: mối thợ không trao đổi trực tiếp để điều phối tổng thể mà phản hồi trước biến đổi vật lý cục bộ do cá thể trước để lại (như hạt đất đắp hay trụ vòm mới hình thành), qua vòng khép kín “hành vi cá thể – biến đổi môi trường – phản hồi cá thể sau” làm tự nổi lên kiến trúc ba chiều phức tạp<sup>[6]</sup>.

Thí nghiệm và mô hình vật lý hiện đại cho thấy quá trình tự tổ chức chịu sự dẫn dắt kết hợp của nhiều tín hiệu vật lý và hóa học:

- **Độ cong bề mặt và khuôn mẫu hình học**: Calovi và cs. (2019) theo dõi định lượng 3D giai đoạn đầu xây ụ ở *Macrotermes* và phát hiện hoạt động đắp đất tương quan ổn định với **độ cong bề mặt (*surface curvature*)** cục bộ chứ không phải độ dốc hay độ cao tuyệt đối; tín hiệu địa hình này cung cấp “trí nhớ vật lý” bền bỉ hơn pheromone bay hơi, đủ kích phát tự phát sự hình thành các trụ và vách giao cắt<sup>[3]</sup>. Facchini và cs. (2020) tiếp tục kết hợp mô hình trường pha theo độ cong trung bình cục bộ với chụp micro-CT tổ giấy trên cây của *Nasutitermes*, tái hiện chính xác các khoang tầng đều đặn có tôpô mặt yên ngựa<sup>[5]</sup>.

- **Ẩm độ cục bộ, thông lượng bay hơi và gradient dòng khí**: Mối thợ cực kỳ nhạy với độ ẩm và tốc độ bay hơi. Chỗ vỡ hoặc gờ nhô trên thành tổ chịu tốc độ bay hơi nước lớn hơn do gió và diện tích bề mặt, thu hút mối thợ liên tục đắp hạt đất ẩm cho đến khi bịt kín và xóa bỏ gradient ẩm độ; trong khi đó vi dòng khí và gradient nồng độ CO₂ dẫn hướng tuyến và tự điều chỉnh đường kính ống thông gió<sup>[11,22]</sup>.

- **Khuôn mẫu hóa học và định vị buồng chúa**: Pheromone bay hơi tiết ra từ bụng mối chúa tạo gradient nồng độ ổn định đóng vai trò “khuôn mẫu kiến trúc” tự nhiên, dẫn dắt mối thợ xây vách buồng chúa dày ở bán kính cố định, vừa tránh chạm vào bụng phình to của chúa vừa mở rộng đồng bộ khi mối chúa lớn lên<sup>[14]</sup>.

### 2. Chức năng lý hóa và sinh học của vật liệu xây tổ

Mối không đắp đất nguyên trạng một cách thụ động mà sàng lọc hạt và trộn chất kết dính sinh học để tạo độ bền cơ học, đệm nhiệt ẩm và khả năng kháng khuẩn vượt trội<sup>[11,14]</sup>:

- **Phân loại hạt đất và làm giàu sét**: Nhiều loài đắp ụ (như *Macrotermes*, *Odontotermes*) khai thác lớp đất sâu giàu sét (*clay*) và bột mịn (*silt*), tránh cát thô, khiến tỷ lệ sét ở ụ mối cao hơn hẳn đất mặt xung quanh<sup>[11,14]</sup>. Tỷ lệ sét cao kết hợp chất nhầy mucin và polysaccharide trong nước bọt tạo nên cấu trúc vi lỗ dày đặc sau khi khô, vừa chịu nén tốt vừa hút – giữ ẩm mao dẫn hiệu quả.

- **Vữa phân (*Faecal mortar*)**: Đa số mối không trồng nấm (như Heterotermitidae, Nasutitermitinae, *Cubitermes*) dùng phân bán lỏng làm chất kết dính và lớp trát chính. Giàu dư lượng lignin chưa tiêu hóa hết và khoáng chất, vữa phân khô thành màng kỵ nước hoặc bán thấm giúp gia cố thành đường hầm ngầm chống sập, đồng thời chứa chất kháng khuẩn nội sinh và chất chuyển hóa của xạ khuẩn cộng sinh giúp ức chế nấm gây bệnh đất<sup>[4,14]</sup>.

- **Vật liệu giấy tổ (*Carton*)**: Vật liệu cốt lõi của tổ trên cây và một số tổ ngầm, trộn từ sợi thực vật nhai nát, phân giàu lignin, nước bọt và ít hạt khoáng<sup>[14]</sup>. Carton có khối lượng riêng và độ dẫn nhiệt thấp nên nhẹ, cách nhiệt và chống thấm: vỏ ngoài cứng đặc chống mưa xối, lõi trong dạng tổ ong nhẹ giảm tải cho cành cây<sup>[14]</sup>.

## 3. Phổ toàn diện các dạng tổ, phân vùng chức năng nội tổ và mạng lưới đa tổ {#sec-3}

### 1. Bốn nhóm tổ cơ bản và các phân nhóm

Vị trí, hình thái và vật liệu tổ mối biến thiên phong phú theo họ chi, chế độ ăn và sinh cảnh (Noirot & Darlington, 2000; Korb, 2011)<sup>[11,14]</sup>:

| Nhóm tổ lớn | Phân nhóm | Đặc điểm cấu trúc và vật liệu | Nhóm đại diện |
| --- | --- | --- | --- |
| **Đường hầm trong gỗ** (*Wood galleries*) | Đường hầm gỗ khô / gỗ ẩm / cây sống | Đục trực tiếp trong gỗ thành khoang dẹt và đường hầm hẹp, không có vỏ tổ ngoài; mối gỗ khô chất hạt phân lục lăng vào khoang bỏ hoặc đẩy qua lỗ xả rồi bịt bằng nước bọt và phân<sup>[14]</sup> | *Cryptotermes*, *Incisitermes* (gỗ khô); *Zootermopsis* (gỗ ẩm); *Neotermes* và *Glyptotermes* (đa số ở gỗ chết/gỗ ẩm hoặc phần chết thân cây sống, vài loài làm tổ trong mô cây sống) |
| **Tổ ngầm** (*Subterranean nests*) | Tổ ngầm khuếch tán | Không có khối tổ trung tâm duy nhất, gồm mạng đường hầm chằng chịt và khoang ăn/nuôi ấu trùng phân tán, xây lớp bùn che và ống đường mối kín (*shelter tubes*) khi ra ngoài<sup>[14]</sup> | *Reticulitermes*, *Heterotermes* |
|  | Tổ ngầm tập trung | Tổ chính hình cầu, trứng hoặc xốp có ranh giới rõ dưới đất (lõi carton, khoang vườn nấm hoặc buồng đất tinh xảo), đôi khi có khoảng trống quanh tổ và tổ vệ tinh | *Coptotermes* (lõi carton ở một số loài), *Hodotermes* (tổ cầu sâu chứa cỏ), *Apicotermes* (tổ dốc xoắn ốc) |
| **Tổ trên cây và tổ ký cư** (*Arboreal & inquiline nests*) | Tổ carton trên cây | Tổ carton hình cầu, bầu dục hoặc u bướu bám vào chạc thân hay cành, vỏ ngoài chống thấm, lõi tổ ong, nối với đất và tán cây bằng đường carton dọc vỏ cây<sup>[14]</sup> | *Nasutitermes*, *Microcerotermes*, *Constrictotermes* |
|  | Tổ lõi thân cây sống | Nằm trong lõi rỗng thân cây sống, lấp khoang carton và nối xuống đất qua rễ cây | Một số loài *Coptotermes* nhiệt đới và Úc |
|  | Tổ ký cư và chiếm tổ thứ cấp | Sống nhờ trong vách ngoài hoặc khoang bỏ hoang của ụ lớn do loài mối khác xây (như *Cornitermes*, *Macrotermes*) | *Inquilinitermes*, *Termes*, một số *Microcerotermes* và Apicotermitinae |
| **Ụ mối nổi** (*Epigeal mounds*) | Ụ ống khói hở | Đỉnh hoặc sườn có miệng ống khói rộng thông thẳng ra ngoài, tận dụng lực đẩy nhiệt và gradient tốc độ gió (hiệu ứng Venturi) khi gió mạnh để trao đổi khí<sup>[11,14]</sup> | *Macrotermes subhyalinus*, một số loài *Odontotermes* |
|  | Ụ kín kiểu nhà thờ / tháp cao | Vỏ ngoài kín hoàn toàn nhưng đầy vi lỗ, cao 2–5 m (cực đại 5–9 m), bên trong có ống gió rộng và ống khói trung tâm thông gió đối lưu nhiệt ngày đêm kiểu “phổi”<sup>[10,11,15]</sup> | *Macrotermes bellicosus*, *M. michaelseni*, *M. natalensis*, *Odontotermes obesus* |
|  | Ụ phức hợp vỏ sét / carton (không trồng nấm) | Vỏ ngoài bằng sét cứng, lõi trong dày đặc khoang carton; chiều cao tùy loài, *Nasutitermes triodiae* ở Úc đạt cực đại 5–7 m còn *Cornitermes cumulans* ở Tân Nhiệt đới thường cao ~1–2 m | *Nasutitermes triodiae*, *Cornitermes cumulans* |
|  | Ụ hình nấm và hình tháp chùa | Do mối ăn đất rừng mưa và thảo nguyên ẩm xây từ đất tiêu hóa giàu hữu cơ, cao vài chục cm, có mái tán một hoặc nhiều tầng phân dòng mưa lớn<sup>[14]</sup> | *Cubitermes* (hình nấm), *Thoracotermes*, *Procubitermes* |
|  | Ụ la bàn (từ hướng) | Hình nêm dẹt mỏng cao tới 3–4 m, trục dài hướng bắc–nam, kết hợp điều hòa bức xạ mặt trời mùa khô và tránh ngập mùa mưa<sup>[9]</sup> | *Amitermes meridionalis*, *A. laurensis* |
|  | Ụ thu hoạch vùng khô hạn | Ụ đất thấp cứng hình vòm hoặc nón chứa nhiều kho tích trữ hạt cỏ khô và thực vật vụn | *Tumulitermes*, *Drepanotermes* (Úc) |

### 2. Phân vùng chức năng tinh vi trong tổ và vi kiến trúc kinh điển

Tổ tách khối trưởng thành không phải khoang rỗng đồng nhất. Theo phân vùng kinh điển của Noirot, tổ phức tạp chia từ trong ra ngoài thành ba tầng chức năng<sup>[14]</sup>:

- **Nội tổ (*Endoecie*)**: Khu cư trú và sinh sản cốt lõi gồm **buồng chúa (*royal cell*)**, **khu nuôi ấu trùng (*nursery*)** và **khoang vườn nấm (*fungus comb chambers*)** ở mối trồng nấm. Buồng chúa có vách sét cực dày cứng hoặc carton mật độ cao, chỉ chừa lỗ hẹp vừa mối thợ và lính đi qua nhưng nhỏ hơn nhiều bề ngang bụng mối chúa để cách ly vật lý khỏi kẻ thù; khu nuôi ấu trùng nằm ở vùng trung tâm ổn định nhiệt; mối thu hoạch vùng khô (*Hodotermes*, *Drepanotermes*) bố trí **kho hạt cỏ (*granaries*)** khô quanh vùng lõi<sup>[14]</sup>.

- **Khoang bao quanh tổ (*Paraecie*)**: Lớp khoảng trống liên tục giữa vỏ nội tổ và đất xung quanh hoặc vỏ ngoài ở nhiều tổ ngầm tập trung và ụ mối, giúp cách nhiệt, thoát nước chống úng và đóng vai trò hào vật lý ngăn kẻ săn mồi dưới đất đào thẳng vào lõi tổ<sup>[14]</sup>.

- **Ngoại tổ (*Exoecie*)**: Các cấu trúc phụ bên ngoài vỏ tổ chính như ống thông khí, đường hầm kiếm ăn tỏa tia dưới đất, lớp bùn che mặt đất cùng **khe bay (*flight slits*)** và bệ cất cánh mối thợ dựng tạm trước mùa phân đàn.

Một số nhóm còn tiến hóa những vi kiến trúc đặc sắc:

- **Tổ xoắn ốc ngầm của *Apicotermes***: Tuy nằm sâu trong đất, mối ăn đất châu Phi thuộc chi *Apicotermes* xây tổ hình trứng hoặc hình thoi gồm nhiều tầng ngang cách đều nối với nhau bằng **đường dốc xoắn ốc (*helical ramps*)** đều đặn, vỏ ngoài đục các vòng **lỗ vách (*wall pores*)** hoặc khe thông khí cực kỳ quy củ giúp khuếch tán khí hiệu quả trong đất sâu<sup>[14]</sup>.

- **Vi kiến trúc chắn mưa trên thân cây rừng mưa**: Một số loài rừng mưa như *Procubitermes* không chỉ dựng tổ nhiều tán dù trên thân cây mà còn đắp phía trên tổ các hàng **gờ chữ V ngược (*chevron ridges*)** dốc xuống hai bên thân cây để dẫn dòng nước mưa tránh xối ngập tổ bên dưới<sup>[14]</sup>.

### 3. Hệ thống đa tổ (*Polycalism*) và mạng lưới tổ vệ tinh

Nhiều loài mối tách khối lớn (*Coptotermes*, *Nasutitermes*, *Macrotermes*, *Microcerotermes*) phát triển **hệ thống đa tổ (*polycalism*)**: một tập đoàn duy trì đồng thời một tổ chính chứa vua chúa nguyên thủy và nhiều tổ vệ tinh (*calies*) liên thông bằng đường hầm ngầm hoặc lối chạy trên cây<sup>[14]</sup>. Tổ vệ tinh giảm mạnh chi phí vận chuyển thức ăn đường dài và đệm dao động vi khí hậu; khi tổ chính bị kẻ thù phá hủy hoặc nhiễm bệnh cục bộ, cư dân tổ vệ tinh nhanh chóng bịt đường thông và thậm chí phân hóa mối sinh sản bổ sung (*neotenics*) để duy trì nòi giống, nâng cao khả năng phân tán rủi ro.

## 4. Vi khí hậu ụ mối, cơ chế thông gió và sửa chữa động {#sec-4}

### 1. Thông gió “kiểu phổi” của ụ mối và ụ la bàn ở Úc

Quá trình trao đổi chất của tập đoàn mối trồng nấm khổng lồ cùng hệ vườn nấm tiêu thụ liên tục O₂ và giải phóng lượng lớn CO₂ cùng nhiệt trao đổi chất; nếu thiếu trao đổi khí hiệu quả, các khoang ngầm kín sẽ nhanh chóng ngạt thở. Hơn hai thập kỷ đo dòng khí và khí đánh dấu tại chỗ cho thấy chức năng sinh lý cốt lõi của ụ mối gần với một **“lá phổi” ngoại vi (*respiratory organ*)** hơn là một máy điều hòa hằng nhiệt đơn thuần<sup>[22]</sup>.

- **Thông gió đối lưu “kiểu phổi” do chênh lệch nhiệt ngày đêm**: Turner (2001) trong nghiên cứu đánh dấu khí trên ụ kín của *Macrotermes michaelseni* tại Namibia lần đầu chỉ ra dao động tức thời của tốc độ và hướng gió mặt đất xuyên qua thành ụ xốp tạo dòng trao đổi khí qua lại kiểu thủy triều kết hợp lực nổi trao đổi chất<sup>[22]</sup>. Turner và Soar (2008) tiếp tục đính chính cách hiểu sai trong kiến trúc mô phỏng sinh học về mô hình “ống khói nhiệt áp một chiều”. Năm 2015, King, Ocko và Mahadevan công bố trên *PNAS* kết quả đo dòng khí trực tiếp tại chỗ trong ụ *Odontotermes obesus* ở Ấn Độ<sup>[10]</sup>: ban ngày, các rãnh ống vách mỏng ngoại vi (*flutes*) có nhiệt dung nhỏ nóng lên nhanh, đẩy khí ấm đi lên ở ngoại vi và khí mát chìm xuống qua ống khói trung tâm (*chimney*), tạo vòng đối lưu khép kín đưa CO₂ sâu lên bề mặt khuếch tán; ban đêm ngoại vi nguội nhanh hơn nên chiều đối lưu đảo ngược, hoàn tất một chu kỳ hô hấp kiểu phổi mỗi 24 giờ<sup>[10]</sup>. Ocko và cs. (2017) mở rộng phép đo sang *M. michaelseni* ở châu Phi, xác nhận đối lưu nhiệt mặt trời ngày đêm cũng là cơ chế thông gió cốt lõi của ụ mối châu Phi với sự bất đối xứng theo góc chiếu mặt trời<sup>[15]</sup>. Ở ụ có miệng ống khói hở (như *Macrotermes subhyalinus*), gió mạnh qua đỉnh ống khói cao còn tạo **hiệu ứng Venturi (*Venturi effect*)** hút khí thải ra ngoài nhờ áp suất âm<sup>[11]</sup>.

- **Ụ mối la bàn (từ hướng) ở Úc**: Trên các đồng bằng ngập lụt theo mùa ở miền bắc Úc, *Amitermes meridionalis* và loài gần gũi *A. laurensis* xây các **ụ la bàn** (*compass mounds* / *magnetic mounds*) hình nêm dẹt mỏng cao 3–4 m với trục dài luôn hướng bắc–nam, hai mặt phẳng rộng quay về chính đông và chính tây<sup>[9]</sup>. Mùa khô, hai mặt đông–tây rộng đón nắng góc thấp buổi sáng và chiều để ấm lên nhanh, còn buổi trưa nắng gắt chỉ phơi sống đỉnh hẹp để tránh quá nhiệt; Jacklyn (1992) bằng mô hình bức xạ mặt trời, thí nghiệm xoay ụ và phân tích truyền nhiệt chứng minh độ lệch hướng tinh tế giữa các quần thể địa lý tương ứng chính xác với gió và độ che bóng tại chỗ nhằm giữ mức nhiệt ổn định trên vách đông<sup>[9]</sup>. Mùa mưa khi đồng cỏ ngập nước, cấu trúc nêm cao cho phép cả tập đoàn di chuyển lên khoang khô phía trên tránh lũ.

### 2. Cân bằng nhiệt ẩm, thích nghi sinh cảnh khắc nghiệt và sửa chữa động

- **Duy trì ẩm độ cao và đào sâu lấy nước ở vùng khô hạn**: Do lớp biểu bì rất mỏng, nhiều loài mối ngầm và đắp ụ cần duy trì ẩm độ tương đối trong tổ rất cao (thường trên 95%) để tránh mất nước<sup>[14]</sup>. Ngoài vách tổ kín và nước trao đổi chất, các nhóm sống ở hoang mạc và xavan bán khô hạn (*Psammotermes*, *Anacanthotermes*, một số *Macrotermes*) đào giếng thẳng đứng sâu hàng chục mét — có khi tới tận mực nước ngầm — mang đất ẩm và nước về tổ vừa cấp ẩm vừa làm mát bay hơi<sup>[11,14]</sup>.

- **Di cư thẳng đứng theo mùa ở vùng ôn đới**: Nhiều loài mối ngầm ôn đới (như một số *Reticulitermes*) không có ụ cách nhiệt; khi mặt đất đóng băng mùa đông, tập đoàn di chuyển xuống sâu qua mạng đường hầm tới tầng đất không đóng băng rồi trở lại tầng nông vào mùa xuân.

- **Sửa chữa nhanh chỗ vỡ và cân bằng tái tạo động**: Khi vách ụ hoặc đường bùn bị thủng, luồng khí, ánh sáng và thay đổi ẩm độ lập tức gọi mối lính lao ra canh gác trong khi đông đảo mối thợ mang hạt đất ẩm trộn nước bọt bịt kín trong vài phút đến vài giờ. Ở thang thời gian dài, ụ mối lớn luôn ở trạng thái cân bằng động giữa xói mòn do mưa và sự tu bổ liên tục của mối thợ theo quy mô tập đoàn và mùa vụ<sup>[11,22]</sup>.

## 5. Phân hóa hình thái mối lính và phòng vệ cơ học {#sec-5}

Kiến là kẻ thù săn mồi lớn nhất của mối. Trước các cuộc tập kích liên miên từ kiến và chân khớp khác, mối đã tiến hóa đẳng cấp **mối lính (*soldier caste*)** bất thụ chuyên trách phòng vệ. Do đầu và hàm trên biến hóa cực độ thành vũ khí, đại đa số mối lính mất khả năng tự ăn và sống nhờ mối thợ mớm suốt đời.

### 1. Đa hình thái ở mối lính

Tùy ổ sinh thái và mức độ phức tạp của phân công phòng vệ, mối lính chia làm ba loại:

- **Mối lính đơn hình (*Monomorphic*)**: Đại đa số loài mối (Kalotermitidae, *Reticulitermes*, *Coptotermes*, đa số mối ăn đất) chỉ có một cỡ lính.

- **Mối lính lưỡng hình (*Dimorphic*)**: Phổ biến ở *Macrotermes*, *Odontotermes*, *Schedorhinotermes*, *Rhinotermes* và một phần Nasutitermitinae. Lính lớn và lính nhỏ khác xa nhau về kích thước, cấu tạo và chiến thuật: ở *Macrotermes*, lính nhỏ đông đảo, linh hoạt đi cùng mối thợ trên tuyến kiếm ăn, còn lính lớn giáp dày hàm to vừa giữ lõi tổ và trục chính vừa tuần tra rìa nguồn thức ăn ở nhiều loài; ở *Rhinotermes*, lính lớn có hàm cắn khỏe còn lính nhỏ thoái hóa hàm, tiến hóa môi trên chẻ dạng chổi chuyên quét độc dịch tuyến trán<sup>[21]</sup>.

- **Mối lính tam hình (*Trimorphic*)**: Một số ít loài mối trồng nấm châu Phi (như *Acanthotermes acanthothorax*) phân hóa ba dạng lớn, trung, nhỏ tương ứng phòng vệ lõi tổ, trục chính và tuyến kiếm ăn ngoại vi.

### 2. Phổ hình thái và cơ sinh học của phòng vệ cơ học

Theo phân loại kinh điển của Prestwich (1984) và đánh giá lại bằng phân tích hình dạng mở rộng vỏ đầu – hàm trên của Scholtz, MacLeod và Eggleton (2008), phòng vệ cơ học chia thành ba nhóm chính<sup>[17,18]</sup>:

| Nhóm phòng vệ cơ học | Phân loại hình thái | Đặc điểm cơ sinh học và hình thái | Nhóm đại diện |
| --- | --- | --- | --- |
| **Cắn, đâm cắt và kẹp nghiền** (*Biting & crushing*) | Kẹp nghiền nặng / cắn răng cưa | Vỏ đầu hóa cứng cao, hàm trên thô khỏe có nhiều răng sắc; cơ khép hàm cực mạnh cắt đứt chi hoặc nghiền vỡ vỏ kẻ địch<sup>[17]</sup> | *Mastotermes*, *Zootermopsis*, Kalotermitidae, *Microcerotermes* |
|  | Đâm cắt hình liềm / móc câu | Hàm trên mảnh trơn như lưỡi liềm hoặc có móc cong vào trong, chuyên đâm xuyên và cắt cuống bụng/cổ kiến (một số như *Coptotermes* kết hợp phun keo tuyến trán) | *Macrotermes*, *Syntermes*, *Coptotermes*, *Drepanotermes* |
| **Hàm búng đàn hồi** (*Snapping mandibles*) | Búng đối xứng (*Symmetric*) | Hai hàm mảnh đối xứng tì ép vào nhau tích trữ thế năng đàn hồi rồi trượt bung tốc độ cao; *Termes panamaensis* đạt vận tốc tuyến tính cực đại ~67 m/s (~241 km/h)<sup>[19]</sup> | *Termes*, *Cavitermes*, *Inquilinitermes* |
|  | Búng bất đối xứng (*Asymmetric*) | Hai hàm xoắn vặn bất đối xứng mạnh; hàm trái tì vào hàm phải tích năng rồi bật mạnh về phía trước-trái; *Pericapritermes nitobei* đạt 89,7–132,4 m/s trong 8,68 μs với lực va đập 105,8–156,2 mN, hạ gục 90–100% kiến ăn tạp chỉ bằng một cú búng — nằm trong nhóm chuyển động nhanh nhất giới động vật (vượt kiến hàm bẫy *Odontomachus* 35–64 m/s và kiến *Mystrium camillae* ~90 m/s)<sup>[12]</sup> | Mirocapritermitinae (*Pericapritermes*), Neocapritermitinae (*Neocapritermes*, *Planicapritermes* đầu dẹt hợp khe hẹp), Termitinae (*Capritermes*) |
| **Nút chặn lỗ** (*Phragmosis*) | Lính “đầu nút” điển hình (*Plug-headed*) | Vỏ đầu ngắn trụ, trán cắt cụt đột ngột phẳng hoặc hơi lõm với biểu bì cực dày nhám; hàm ngắn thu gọn dưới trán, dùng mặt trán bịt khít lỗ gỗ như “nút chai sống”<sup>[17,18]</sup> | *Cryptotermes*, *Calcaritermes*, một số loài *Glyptotermes* |

## 6. Phòng vệ hóa học, tiến hóa tuyến tiết và phòng vệ tự nổ hy sinh {#sec-6}

### 1. Tiến hóa giải phẫu các tuyến phòng vệ và nhóm hợp chất chính

Bên cạnh vũ khí cơ học thuần túy, mối tiến hóa nhiều tuyến ngoại tiết phòng vệ. Trung tâm là **tuyến trán (*frontal gland*)** đặc trưng của nhóm Neoisoptera (theo hiệu chỉnh hệ gen của Hellemans và cs., 2024 gồm 7 họ: Heterotermitidae, Rhinotermitidae *s.s.*, Psammotermitidae, Termitogetonidae, Stylotermitidae, Serritermitidae và Termitidae<sup>[8]</sup>), tiết chất phòng vệ qua lỗ **thóp (*fontanelle*)** giữa đỉnh đầu. Theo gradient tiến hóa, tuyến trán phát triển từ túi nhỏ trong đầu (*Reticulitermes*) thành túi chứa khổng lồ kéo dài chiếm phần lớn khoang ngực – bụng (*Coptotermes*, *Prorhinotermes*, *Globitermes*), rồi tới cơ quan phun áp suất cao nối liền mũi hình nón (Nasutitermitinae)<sup>[21]</sup>. Trong khi đó, họ cơ sở Mastotermitidae (không có tuyến trán) và một số loài Macrotermitinae thoái hóa tuyến trán dùng **tuyến nước bọt (tuyến môi dưới, *labial glands*)** phát triển mạnh tiết quinone ăn mòn hoặc dịch protein dính<sup>[21]</sup>.

Tổng hợp 126 nghiên cứu gốc, Šobotník, Jirošová và Hanus (2010) phân loại chiến tranh hóa học của mối thành ba nhóm hợp chất cốt lõi<sup>[17,21]</sup>:

- **Terpene (*Terpenes*)**: Gồm monoterpene bay hơi (α-pinene, limonene — vừa là dung môi, chất kích ứng vừa là pheromone báo động), sesquiterpene và nhựa diterpene độ nhớt cao, đặc biệt phong phú ở Nasutitermitinae.

- **Quinone (*Quinones*)**: Có độc tính tế bào mạnh và khả năng liên kết chéo protein, gây bỏng biểu bì địch và nhanh chóng sẫm màu đông cứng khi tiếp xúc; gặp ở Mastotermitidae, một số Macrotermitinae (tuyến nước bọt) và dịch tuyến trán của một số Termitidae.

- **Độc chất mạch thẳng và mucopolysaccharide**: Tuyến trán của *Prorhinotermes* (Psammotermitidae) và *Schedorhinotermes* (Rhinotermitidae *s.s.*) tạo nitroalkene hoặc vinyl ketone có độc tính tiếp xúc mạnh; lính *Coptotermes* (Heterotermitidae) phun qua lỗ thóp rộng nhũ tương mucopolysaccharide/lipid trắng như mủ cao su, đông đặc nhanh ngoài không khí trói chặt miệng và chân kiến<sup>[21]</sup>.

### 2. Hiệp đồng cơ học – hóa học và lính mũi vòi (*Nasute soldiers*)

Ở nhiều nhóm Rhinotermitidae *s.s.* (*Rhinotermes*, *Schedorhinotermes*), mối lính giữ hàm trên sát thương đồng thời dùng môi trên kéo dài dạng chổi quét độc dịch tuyến trán lên vết thương hoặc thân địch<sup>[21]</sup>. Ở phân họ Syntermitinae Tân Nhiệt đới (*Cornitermes*, *Armitermes*), mối lính tiến hóa hội tụ mấu trán hình ống nhô ra đi kèm hàm trên cắn khỏe (“lính mũi có hàm”, *mandibulate nasutes*), kết hợp cắn xé cận chiến với bôi dịch tuyến trán.

Đỉnh cao phun hóa chất tầm xa thuộc về **lính mũi vòi thực thụ (*nasutes*)** ở Nasutitermitinae. Hàm trên của chúng thoái hóa gần như mất chức năng cắn, trán kéo dài thành **vòi hình nón (*rostrum / nasus*)** nối với tuyến trán khổng lồ chiếm gần trọn vỏ đầu và ép dẹt não<sup>[18,21]</sup>. Khi gặp nguy, chúng bắn chính xác sợi keo mảnh gồm dung môi monoterpene và nhựa diterpene từ khoảng cách gấp nhiều lần chiều dài cơ thể, lập tức dán chặt râu và chân kiến đồng thời monoterpene bay hơi gọi thêm lính tới vây đánh<sup>[17,21]</sup>. Phân tích hình thái học của Scholtz và cs. (2008) chứng minh lính mũi vòi phun keo và lính hàm búng bất đối xứng là hai đỉnh chuyên hóa hình thái đầu cao nhất và ít chồng lấn nhất trong toàn bộ mối lính<sup>[18]</sup>.

### 3. Phòng vệ tự nổ hy sinh và các nhóm không có mối lính

Trong tập đoàn xã hội bậc cao, mối lính và mối thợ bất thụ không có lợi ích sinh sản trực tiếp nên nhiều lần tiến hóa độc lập **phòng vệ tự nổ hy sinh (*suicidal autothysis / dehiscence*)** trong tình huống cực đoan<sup>[21]</sup>:

- **Vỡ tuyến trán ở lính *Globitermes sulphureus***: Khi bị kiến bao vây, lính loài mối phổ biến Đông Nam Á này co thắt cơ bụng dữ dội làm rách vùng biểu bì yếu mặt bụng ngực (trước đốt háng chân trước), phun trào lượng lớn dịch vàng tươi cực nhớt đông cứng nhanh trong không khí dán chết kẻ thù. Nghiên cứu giải phẫu và mô học của Bordereau và cs. (1997) đính chính nhầm lẫn trước đây cho rằng dịch tiết từ tuyến nước bọt, chứng minh tuyến khổng lồ chiếm khoang ngực–bụng thực chất là tuyến trán biến đổi cực độ đã mất lỗ mở tự nhiên, chỉ giải phóng qua **tự vỡ tuyến trán (*frontal gland dehiscence*)**<sup>[2]</sup>.

- **“Ba lô xanh” của mối thợ già *Neocapritermes taracua***: Šobotník và cs. (2012) công bố trên *Science* rằng mối thợ loài mối rừng mưa Nam Mỹ này khi về già, hàm mòn và hiệu suất kiếm ăn giảm sẽ tích tụ các tinh thể protein xanh chứa đồng (protein dạng laccase BP76, gọi là “ba lô xanh”) trong cặp túi lưng ngoài ở ranh giới ngực–bụng<sup>[20]</sup>. Khi bị tấn công, mối thợ già “chấm xanh” tự vỡ thành cơ thể khiến BP76 lập tức trộn với tiền chất hydroquinone vô hại từ tuyến nước bọt bên trong, oxy hóa tạo giọt **benzoquinone** cực độc, ăn mòn và bám dính — phản ánh sự phân công nhiệm vụ phòng vệ rủi ro cao theo giá trị kiếm ăn còn lại<sup>[20]</sup>.

- **Vỡ thành cơ thể mối thợ ở Apicotermitinae không có lính**: Nhiều nhánh Apicotermitinae (như *Ruptitermes* ở Tân Nhiệt đới và vài nhóm ăn đất châu Phi) mất hoàn toàn đẳng cấp lính một cách thứ sinh; mối thợ tự vỡ bụng hoặc vùng ngực–bụng để giải phóng dịch ruột nhớt hay dịch thể khoang chống địch<sup>[16]</sup>. Poiani và Costa-Leonardo (2016) nghiên cứu siêu cấu trúc và điện di protein ở *Ruptitermes reconditus*, *R. xanthochiton* và *R. pitan*, chứng minh cấu trúc vỡ đôi ở mặt lưng giữa ngực sau và bụng không phải tuyến ngoại tiết điển hình mà là **cơ quan tự nứt (*dehiscent organs*)** biệt hóa từ tế bào thể mỡ, khi vỡ phóng thích dịch dính giàu protein khuất phục kẻ thù<sup>[16]</sup>.

## 7. Phối hợp phòng vệ tập đoàn, truyền tin báo động và đánh đổi đầu tư phòng vệ {#sec-7}

### 1. Báo động rung nền và pheromone báo động hóa học

Khi kẻ thù xâm nhập, mối huy động nhanh toàn tập đoàn trong mạng hầm tối kín nhờ sự phối hợp giữa rung động cơ học và tín hiệu hóa học:

- **Báo động rung nền**: Nhiều loài (*Zootermopsis*, *Macrotermes*, *Cryptotermes*) đập đầu vào vách hầm (*head-banging / drumming*) hoặc rung thân tần số cao (*tremulation*), phát xung rung tần số thấp truyền xa, ít suy hao qua gỗ hoặc đất tới tận khoang sâu, thúc mối thợ rút lui và dẫn mối lính tập kết về nguồn rung.

- **Pheromone báo động hóa học và phản ứng phân hóa theo đẳng cấp**: Monoterpene bay hơi từ tuyến trán lính Neoisoptera kết hợp với **pheromone dẫn đường (*trail pheromones*)** từ tuyến tấm bụng tạo hệ thống báo động hai kênh<sup>[21]</sup>. Tại điểm bị tấn công, chúng gây phản ứng trái ngược: **mối lính** hướng hóa dương và hung hãn xông tới tăng viện, còn **mối thợ** hướng hóa âm hoặc rút lui phòng vệ, nhanh chóng mang trứng và ấu trùng tới nơi an toàn trong khi một số đắp đất bịt đường hầm<sup>[21]</sup>.

### 2. Phòng vệ hình học kiến trúc, chiến thuật mối thợ và đội hình kiếm ăn lộ thiên

- **Hình học đường hầm và xây tường cô lập (*walling-off / entombment*)**: Lối vào và trục chính của tổ ngầm, tổ carton thường là nút cổ chai hẹp một chiều, mê cung phân nhánh và ngõ cụt giả làm vô hiệu ưu thế quân số của kiến và nhân sức chiến đấu cho vài mối lính chốt cửa<sup>[14]</sup>. Khi phòng tuyến vỡ hoặc bùng phát dịch bệnh cục bộ, mối thợ lập tức **xây tường cô lập** bằng bùn và phân trong vài phút, thậm chí niêm phong cả lính nhà đang tử chiến hoặc khoang nhiễm bệnh bên ngoài để bảo toàn tập đoàn lõi<sup>[14]</sup>. Mối thợ một số loài ăn đất (*Cubitermes* và vài Apicotermitinae không lính) còn cong bụng bôi phân dính hoặc xua đuổi lên miệng và râu kẻ xâm nhập (**phòng vệ bằng phân**).

- **Ẩn nấp kín đáo so với đội hình hành quân lộ thiên**: Phần lớn mối ngầm và mối gỗ hoạt động ban đêm trong đường bùn kín. Trái lại, một số ít loài kiếm ăn lộ thiên (*Hospitalitermes*, *Longipeditermes* ở Đông Nam Á; *Hodotermes* và vài *Macrotermes* ở châu Phi) hành quân dài không có vỏ bùn che: mối thợ không vũ trang đi dày đặc ở giữa, hai bên là hàng mối lính quay mặt ra ngoài tạo thành “hàng rào sống” di động<sup>[14,17]</sup>.

- **Phòng vệ biên giới khác tổ cùng loài**: Mối tách khối nhận diện bạn cùng tổ chủ yếu qua phổ **hydrocarbon biểu bì (*cuticular hydrocarbons, CHCs*)**; khi gặp cá thể khác tổ có CHCs không khớp, lính và thợ hai bên giao chiến dữ dội rồi nhanh chóng xây tường cắt đứt đường hầm để bảo vệ lãnh thổ.

### 3. Tỷ lệ mối lính và sự đánh đổi tiến hóa vĩ mô

Vì mối lính hoàn toàn bất thụ và phần lớn không tự kiếm ăn, tỷ lệ lính quá cao gây gánh nặng dinh dưỡng, còn quá thấp khiến tổ dễ bị đánh bại. Do đó tỷ lệ mối lính biến thiên rất lớn giữa các loài (phần lớn từ 1%–30%, có thể cao hơn ở vài loài *Hospitalitermes* hoặc Kalotermitidae, và giảm về 0% ở các chi Apicotermitinae không có lính)<sup>[7]</sup> và điều chỉnh linh hoạt theo áp lực săn mồi, dinh dưỡng và quy mô tổ.

Ở tầm tiến hóa vĩ mô, có sự đánh đổi rõ rệt giữa **phòng thủ vật lý của tổ, vũ khí cơ học và vũ khí hóa học**:

- **Nhóm làm tổ một khối trong gỗ**: Dựa vào rào chắn gỗ cứng chắc, ưu tiên **lính đầu nút chặn lỗ** hoặc lính cắn khỏe với số lượng ít, hầu như không phụ thuộc phun hóa chất phức tạp;

- **Nhóm tách khối kiếm ăn ngoài tổ**: Thường xuyên chịu áp lực săn mồi trên mặt đất và tán cây, bức xạ mạnh sang **lính mũi vòi phun keo** chi phí cá thể thấp đánh theo bầy (Nasutitermitinae) hoặc **lính lưỡng hình/tam hình** kết hợp cơ học – hóa học;

- **Nhóm ăn đất dưới lòng đất**: Nhờ lớp đất bảo vệ và đường hầm hẹp, chuyên hóa cao vào **lính hàm búng bất đối xứng** sát thương một đòn, hoặc ở nhiều Apicotermitinae bỏ hẳn đẳng cấp lính để chuyển sang chiến lược bảo trì thấp do mối thợ đảm nhiệm gồm **tự vỡ cơ thể hy sinh**, phòng vệ bằng phân và xây tường cô lập<sup>[12,16,18,21]</sup>.

## 8. Tài liệu tham khảo {#sec-8}

<sup>[1]</sup>Abe, T. (1987). Evolution of life types in termites. In: Kawano, S., Connell, J. H., & Hidaka, T. (Eds.), *Evolution and Coadaptation in Biotic Communities* (pp. 125–148). Tokyo: University of Tokyo Press.

<sup>[2]</sup>Bordereau, C., Robert, A., Van Tuyen, V., & Peppuy, A. (1997). Suicidal defensive behaviour by frontal gland dehiscence in *Globitermes sulphureus* Haviland soldiers (Isoptera). *Insectes Sociaux*, 44(3), 289–297. https://doi.org/10.1007/s000400050049

<sup>[3]</sup>Calovi, D. S., Bardunias, P., Carey, N., Turner, J. S., Nagpal, R., & Werfel, J. (2019). Surface curvature guides early construction activity in mound-building termites. *Philosophical Transactions of the Royal Society B: Biological Sciences*, 374(1774), 20180374. https://doi.org/10.1098/rstb.2018.0374

<sup>[4]</sup>Chouvenc, T., Efstathion, C. A., Elliott, M. L., & Su, N.-Y. (2013). Extended disease resistance emerging from the faecal nest of a subterranean termite. *Proceedings of the Royal Society B: Biological Sciences*, 280(1770), 20131885. https://doi.org/10.1098/rspb.2013.1885

<sup>[5]</sup>Facchini, G., Lazarescu, A., Perna, A., & Douady, S. (2020). A growth model driven by curvature reproduces geometric features of arboreal termite nests. *Journal of The Royal Society Interface*, 17(168), 20200093. https://doi.org/10.1098/rsif.2020.0093

<sup>[6]</sup>Grassé, P.-P. (1959). La reconstruction du nid et les coordinations interindividuelles chez *Bellicositermes natalensis* et *Cubitermes* sp. La théorie de la stigmergie: Essai d'interprétation du comportement des termites constructeurs. *Insectes Sociaux*, 6(1), 41–80. https://doi.org/10.1007/bf02223791

<sup>[7]</sup>Haverty, M. I. (1977). The proportion of soldiers in termite colonies: a list and a bibliography (Isoptera). *Sociobiology*, 2(3), 199–216.

<sup>[8]</sup>Hellemans, S., Rocha, M. M., Wang, M., et al. (2024). Genomic data provide insights into the classification of extant termites. *Nature Communications*, 15, 6724. https://doi.org/10.1038/s41467-024-51028-y

<sup>[9]</sup>Jacklyn, P. M. (1992). "Magnetic" termite mound surfaces are oriented to suit wind and shade conditions. *Oecologia*, 91(3), 385–395. https://doi.org/10.1007/bf00317628

<sup>[10]</sup>King, H., Ocko, S., & Mahadevan, L. (2015). Termite mounds harness diurnal temperature oscillations for ventilation. *Proceedings of the National Academy of Sciences*, 112(37), 11589–11593. https://doi.org/10.1073/pnas.1423242112

<sup>[11]</sup>Korb, J. (2011). Termite mound architecture, from function to construction. In: Bignell, D. E., Roisin, Y., & Lo, N. (Eds.), *Biology of Termites: A Modern Synthesis* (pp. 349–373). Dordrecht: Springer. https://doi.org/10.1007/978-90-481-3977-4_13

<sup>[12]</sup>Kuan, K.-C., Chiu, C.-I., Shih, M.-C., Chi, K.-J., & Li, H.-F. (2020). Termite's twisted mandible presents fast, powerful, and precise strikes. *Scientific Reports*, 10, 9462. https://doi.org/10.1038/s41598-020-66294-1

<sup>[13]</sup>Mizumoto, N., Bourguignon, T., & Kanao, T. (2022). Termite nest evolution fostered social parasitism by termitophilous rove beetles. *Evolution*, 76(5), 1064–1072. https://doi.org/10.1111/evo.14457

<sup>[14]</sup>Noirot, C., & Darlington, J. P. E. C. (2000). Termite nests: architecture, regulation and defence. In: Abe, T., Bignell, D. E., & Higashi, M. (Eds.), *Termites: Evolution, Sociality, Symbioses, Ecology* (pp. 121–139). Dordrecht: Kluwer Academic Publishers. https://doi.org/10.1007/978-94-017-3223-9_6

<sup>[15]</sup>Ocko, S. A., King, H., Andreen, D., Bardunias, P., Turner, J. S., Soar, R., & Mahadevan, L. (2017). Solar-powered ventilation of African termite mounds. *Journal of Experimental Biology*, 220(18), 3260–3269. https://doi.org/10.1242/jeb.160895

<sup>[16]</sup>Poiani, S. B., & Costa-Leonardo, A. M. (2016). Dehiscent organs used for defensive behavior of kamikaze termites of the genus *Ruptitermes* (Termitidae, Apicotermitinae) are not glands. *Micron*, 82, 63–73. https://doi.org/10.1016/j.micron.2015.12.011

<sup>[17]</sup>Prestwich, G. D. (1984). Defense mechanisms of termites. *Annual Review of Entomology*, 29(1), 201–232. https://doi.org/10.1146/annurev.en.29.010184.001221

<sup>[18]</sup>Scholtz, O., MacLeod, N., & Eggleton, P. (2008). Termite soldier defence strategies: a reassessment of Prestwich's classification and an examination of the evolution of defence morphology using extended eigenshape analyses of head morphology. *Zoological Journal of the Linnean Society*, 153(4), 631–650. https://doi.org/10.1111/j.1096-3642.2008.00396.x

<sup>[19]</sup>Seid, M. A., Scheffrahn, R. H., & Niven, J. E. (2008). The rapid mandible strike of a termite soldier. *Current Biology*, 18(22), R1049–R1050. https://doi.org/10.1016/j.cub.2008.09.033

<sup>[20]</sup>Šobotník, J., Bourguignon, T., Hanus, R., Demianová, Z., Pytelková, J., Mareš, M., Foltynová, P., Preisler, J., Cvačka, J., Krasulová, J., & Roisin, Y. (2012). Explosive backpacks in old termite workers. *Science*, 337(6093), 436. https://doi.org/10.1126/science.1219129

<sup>[21]</sup>Šobotník, J., Jirošová, A., & Hanus, R. (2010). Chemical warfare in termites. *Journal of Insect Physiology*, 56(9), 1012–1021. https://doi.org/10.1016/j.jinsphys.2010.02.012

<sup>[22]</sup>Turner, J. S. (2001). On the mound of *Macrotermes michaelseni* as an organ of respiratory gas exchange. *Physiological and Biochemical Zoology*, 74(6), 798–822. https://doi.org/10.1086/323990

<sup>[23]</sup>Turner, J. S., & Soar, R. C. (2008). Beyond biomimicry: What termites can tell us about realizing the living building. *Proceedings of the First International Conference on Industrialized, Integrated, Intelligent Construction (I3CON)*, Loughborough University, 221–237.
