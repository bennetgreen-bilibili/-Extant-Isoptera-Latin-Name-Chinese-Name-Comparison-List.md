---
layout: default
title: Hệ gen, nhiễm sắc thể và di truyền biểu sinh ở mối
description: "Tổng quan các cột mốc giải trình tự hệ gen và hệ gen học so sánh ở mối, tiến hóa các họ gen cảm nhận hóa học và miễn dịch, kiểu nhân và chuỗi chuyển đoạn nhiễm sắc thể giới tính trong giảm phân ở cá thể đực, methyl hóa DNA và điều hòa đẳng cấp bằng RNAi, cùng phân tích yếu tố chuyển vị và chuyển gen ngang."
lang: vi
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [mối, hệ gen, nhiễm sắc thể, chuỗi chuyển đoạn, di truyền biểu sinh, methyl hóa DNA, RNAi, yếu tố chuyển vị]
permalink: /vi/basics/genetics/
---

# Kiến thức cơ bản về mối: Hệ gen, nhiễm sắc thể và di truyền biểu sinh

<p class="muted">← Quay lại <a href="{{ site.base_url }}/vi/basics/">danh mục kiến thức cơ bản</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. Các cột mốc giải trình tự hệ gen và toàn cảnh hệ gen học so sánh</a></li>
  <li><a href="#sec-2">2. Mở rộng, thu hẹp các họ gen và tiến hóa tính xã hội</a></li>
  <li><a href="#sec-3">3. Kiểu nhân và chuỗi chuyển đoạn nhiễm sắc thể giới tính</a></li>
  <li><a href="#sec-4">4. Di truyền biểu sinh, điều hòa không mã hóa và kiểm chứng chức năng bằng RNAi</a></li>
  <li><a href="#sec-5">5. Tiến hóa kích thước hệ gen, động lực yếu tố chuyển vị và phân tích chuyển gen ngang</a></li>
  <li><a href="#sec-6">Tài liệu tham khảo</a></li>
</ul>

## 1. Các cột mốc giải trình tự hệ gen và toàn cảnh hệ gen học so sánh {#sec-1}

Kể từ khi hệ gen tham chiếu đầu tiên của mối được công bố vào năm 2014, hệ gen học về mối đã từng bước phát triển từ các bản phác thảo đọc ngắn ban đầu lên đến các bản lắp ráp đọc dài ở mức nhiễm sắc thể và so sánh quy mô lớn giữa các họ. Những hệ gen cột mốc này trải rộng từ mối bậc thấp sống đơn khối, nhóm chuyển tiếp họ Heterotermitidae cho đến mối bậc cao trồng nấm và ăn đất, tạo thành một chuỗi đối chiếu tiến hóa hoàn chỉnh cùng với chi gián ăn gỗ chị em *Cryptocercus* và các loài gián sống đơn độc như gián Đức (*Blattella germanica*, khoảng 2,0 Gb) và gián phương Đông (*Blatta orientalis*, khoảng 2,88 Gb)<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| Loài / Bộ dữ liệu | Họ và vị thế tiến hóa / xã hội | Công bố và tạp chí | Mức độ lắp ráp và kích thước hệ gen | Số gen mã hóa protein dự đoán | Phát hiện hệ gen học cốt lõi |
| --- | --- | --- | --- | --- | --- |
| Mối gỗ ẩm Nevada / *Zootermopsis nevadensis* | Archotermopsidae; mối bậc thấp, sống đơn khối, mối giả thợ có tính dẻo phát triển cao | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | Bản phác thảo đọc ngắn; ước tính ~562 Mb (lắp ráp ~491 Mb) | ~15.100 | **Hệ gen tham chiếu mối đầu tiên**; mở rộng và tăng biểu hiện ở mối vua các gen liên quan đến sinh sản đực; phân hóa các họ thụ thể hóa học; mức methyl hóa DNA cao và ghép nối thay thế thiên lệch theo đẳng cấp |
| Mối trồng nấm Natal / *Macrotermes natalensis* | Termitidae (Macrotermitinae); mối bậc cao, trồng nấm, mối thợ thật bất thụ vĩnh viễn | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | Bản phác thảo đọc ngắn; ước tính ~1,3 Gb (lắp ráp ~1,17–1,31 Gb) | ~16.310 | **Hệ gen mối bậc cao đầu tiên**; phân tích kết hợp với nấm cộng sinh *Termitomyces* và metagenome đường ruột từng đẳng cấp, ba bên bao phủ 111/128 họ glycoside hydrolase đã biết |
| Mối gỗ khô / *Cryptotermes secundus* | Kalotermitidae; mối gỗ khô đơn khối, đàn đơn giản | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | Đọc ngắn (nâng cấp PacBio HiFi năm 2023); ~1,0–1,3 Gb | ~13.170–18.036 | So sánh với gián Đức ~2,0 Gb và 16 loài côn trùng khác, cho thấy nguồn gốc tính xã hội thật ở mối đi kèm tiến hóa thích nghi mạnh mẽ của gen tổng hợp/cảm nhận pheromone, tái cấu trúc điều hòa gen và biến động yếu tố chuyển vị |
| Mối nhà Đài Loan / *Coptotermes formosanus* | Heterotermitidae; mối đất đa khối, loài gây hại công trình nghiêm trọng toàn cầu | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | Bản phác thảo (CopFor1.0); ~876 Mb | ~12.983 | Bản phác thảo hệ gen đầu tiên của *C. formosanus*, tập trung giải mã phức hợp pyruvate dehydrogenase (PDC) và đặc điểm gen chuyển hóa năng lượng |
| Mối đất Nhật Bản / *Reticulitermes speratus* | Heterotermitidae; nhóm chuyển tiếp từ mối bậc thấp sang bậc cao, có AQS | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | Bản phác thảo chất lượng cao; lắp ráp ~881 Mb (ước tính dòng chảy tế bào ~1,0 Gb) | ~15.591 | Kết hợp hệ gen, hệ phiên mã đa đẳng cấp và hệ methyl hóa, chứng minh **lặp gen nối tiếp** (lipocalin, cellulase, lysozyme, GGPP synthase và các gen đặc hữu của mối) thúc đẩy chuyên hóa đẳng cấp |
| Mối đất châu Âu / *Reticulitermes lucifugus* | Heterotermitidae; mối đất đa khối, có AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Bản phác thảo đọc ngắn Illumina; 811 Mb (N50 = 0,04 Mb) | — | Nguồn dữ liệu hệ gen *Reticulitermes* châu Âu, được dùng rộng rãi trong so sánh liên loài với *Cryptocercus* và gen xác định giới tính *Doublesex* |
| **Bộ dữ liệu 47 hệ gen bộ Gián (Blattodea)** (45 loài mối + *Cryptocercus* + *Blatta orientalis*) | Bao phủ 11/13 họ mối và 12/18 phân họ Termitidae | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | Đọc dài ONT + Omni-C/Hi-C (22 bản gần mức nhiễm sắc thể); mối 0,481–1,706 Gb | Mối 13.939–26.016 (BUSCO trung vị 99,4%) | Chứng minh kích thước hệ gen mối tương quan thuận rất chặt với tỷ lệ yếu tố chuyển vị (R<sup>2</sup>=0,909); sự mở rộng hệ gen và số lượng gen ở các nhánh phái sinh của Termitidae trùng khớp với nguồn gốc tập tính ăn đất |
| Mối đất ngực đen / *Reticulitermes chinensis* | Heterotermitidae; loài gây hại công trình và lâm nghiệp quan trọng tại Trung Quốc | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **mức nhiễm sắc thể** (21 giả nhiễm sắc thể, neo 94%); 1,02 Gb (N50 = 47,29 Mb) | 23.733 (BUSCO 97,6%) | Hệ gen tham chiếu mức nhiễm sắc thể có độ liên tục cao của chi *Reticulitermes*, trình tự lặp chiếm 48,74% |
| Gián ăn gỗ Bắc Mỹ và châu Á / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae; nhóm chị em của mối (gián ăn gỗ chăm sóc con cái từ cả bố lẫn mẹ) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C gần mức nhiễm sắc thể; *C. punctulatus* 1,189 Gb, *C. meridianus* 0,820 Gb | 18.688 / 15.909 (BUSCO >99,5%) | Xác nhận sự tinh giản hệ gen, thu hẹp thụ thể ionotropic, methyl hóa CpG hai đỉnh trên thân gen và nới lỏng áp lực chọn lọc (dN/dS cao) đều **xảy ra trước khi tính xã hội thật ở mối hình thành**, khởi phát ngay từ giai đoạn gián ăn gỗ |

Hai hệ gen năm 2014 của *Zootermopsis nevadensis* và *Macrotermes natalensis* đã định vị hai cực của phổ phức tạp xã hội ở mối<sup>[1,2,20]</sup>. Trong khi đó, các bộ dữ liệu hệ gen đọc dài mức nhiễm sắc thể quy mô lớn giai đoạn 2025–2026 (47 hệ gen Blattodea, hai loài *Cryptocercus* và các nghiên cứu so sánh liên nhóm giữa gián ăn gỗ với mối) đã hiệu chỉnh nhiều suy luận trước đây: nhiều đặc trưng hệ gen từng được quy cho bản thân tính xã hội thật (như thu nhỏ hệ gen, thu hẹp thụ thể hóa học, mất một số gen miễn dịch) thực chất đã xảy ra ngay ở tổ tiên chung bán xã hội ăn gỗ (giai đoạn *Cryptocercus*). Các đổi mới di truyền cốt lõi sau khi bước vào tính xã hội thật chủ yếu tập trung vào việc khóa chặt chế độ một vợ một chồng nghiêm ngặt, tái lập trình mạng lưới điều hòa đẳng cấp và lặp gen nối tiếp<sup>[5,22,24,26]</sup>.

## 2. Mở rộng, thu hẹp các họ gen và tiến hóa tính xã hội {#sec-2}

### 2.1 Thu hẹp và chuyên hóa định hướng các gen cảm nhận hóa học: lộ trình phân kỳ với bộ Cánh màng

Giao tiếp hóa học là mạch sống giúp các loài côn trùng xã hội duy trì đàn đông đúc, nhưng mối và côn trùng xã hội thuộc bộ Cánh màng (kiến, ong) lại đi theo hai lộ trình tiến hóa hoàn toàn trái ngược đối với các họ gen cảm nhận hóa học:

- **Mô hình thụ thể ionotropic (IRs) ở gián – mối**: Ở loài gián Đức sống đơn độc ăn tạp (*Blattella germanica*), Robertson et al. (2018) phát hiện kho gen cảm nhận hóa học đồ sộ nhất từng biết ở động vật chân khớp — lên tới 431 gen thụ thể vị giác (GRs) và **ít nhất 897 gen thụ thể ionotropic (IRs, gồm 604 gen nguyên vẹn)**, trong khi số lượng thụ thể khứu giác (ORs) tương đối ít (123 gen)<sup>[27]</sup>. Ngược lại, khi chuyển sang sinh cảnh khép kín ăn gỗ, *Cryptocercus* và mối (như *Zootermopsis nevadensis* chỉ giữ lại khoảng 150 IRs) đều trải qua sự **thu hẹp** rõ rệt ở IRs và GRs, phản ánh chuyển dịch sinh thái từ ăn tạp sang ăn gỗ chuyên biệt và làm tổ kín đáo<sup>[1,3,26,27]</sup>.

- **Chuyên hóa định hướng các gen giao tiếp xã hội**: Dù tổng số thụ thể ít hơn gián Đức, mối lại chịu chọn lọc dương mạnh mẽ và biểu hiện thiên lệch theo đẳng cấp ở các **phân họ IR đặc thù**, **lipocalin**, **protein gắn chất mùi (OBPs)** và các họ enzyme tổng hợp pheromone, chuyên trách nhận diện hydrocarbon biểu bì (CHCs) cùng tổ, pheromone hoàng gia và pheromone dẫn đường<sup>[1,3,5]</sup>. Điều này tạo nên sự đối lập tiến hóa phân tử sắc nét với kiến — nhóm phát hiện CHCs thông qua việc mở rộng mạnh mẽ **thụ thể khứu giác (ORs)** (đặc biệt là phân họ 9-exon)<sup>[3,27]</sup>.

### 2.2 Thu hẹp gen miễn dịch cá thể và cơ chế bù trừ bằng miễn dịch xã hội

He et al. (2021) so sánh hệ gen và hệ phiên mã của 18 loài gián và mối đơn độc, bán xã hội và xã hội thật, phát hiện các mốc then chốt trong tiến hóa tính xã hội thật ở mối đi kèm với **sự thu hẹp đa dạng của các họ gen miễn dịch cá thể**<sup>[21]</sup>. Dù các con đường tín hiệu miễn dịch cốt lõi (IMD, Toll, JNK, JAK-STAT) vẫn được bảo tồn, số loại peptide kháng khuẩn tác động giảm đáng kể — trong đó sự mất đi của peptide kháng nấm ***drosomycin*** thậm chí truy ngược về tổ tiên chung của *Cryptocercus* và mối<sup>[21]</sup>. Kết hợp phân tích hành vi và biểu hiện gen, mối đã dùng **miễn dịch xã hội** ở cấp độ đàn để thay thế một phần sự dư thừa tốn kém năng lượng của miễn dịch bẩm sinh cá thể (xem chi tiết tại chương Sinh vật ưa mối, cộng sinh và thiên địch)<sup>[21]</sup>.

### 2.3 Lặp gen nối tiếp, tinh trùng không roi và khóa chặt chế độ một vợ một chồng nghiêm ngặt

- **Lặp gen nối tiếp thúc đẩy đổi mới chức năng đẳng cấp**: Phân tích chi tiết ở *Reticulitermes speratus* của Shigenobu et al. (2022) cho thấy hàng loạt **gen tương đồng lặp nối tiếp (tandem gene duplicates)** nằm sát nhau trên nhiễm sắc thể đã tiến hóa thành các mô hình biểu hiện phân hóa sâu sắc theo đẳng cấp và mô, bao gồm lipocalin (giao tiếp hóa học), cellulase nội sinh (tiêu hóa và trao đổi thức ăn), lysozyme (nhận diện trứng và miễn dịch xã hội), GGPP synthase (phòng vệ hóa học của tuyến trán mối lính) và các gen mới đặc hữu của mối biểu hiện chuyên biệt tại tuyến phụ buồng trứng mối chúa — chứng minh phân chia chức năng và tân chức năng hóa sau lặp nối tiếp là động lực lớn của chuyên hóa đẳng cấp<sup>[5]</sup>.

- **Mất theo bậc các gen roi tinh trùng và chế độ đơn phối nghiêm ngặt**: Nghiên cứu hệ gen học so sánh quy mô lớn của Cui et al. (2026) đăng trên *Science* trải dài từ gián đơn độc, gián ăn gỗ đến nhiều loài mối chứng minh rằng, sau khi chế độ một vợ một chồng nghiêm ngặt loại bỏ cạnh tranh tinh trùng, các gen mã hóa lắp ráp roi và vận động sợi trục tinh trùng đã bị **mất dần theo bậc**: loài mối cơ sở nhất là *Mastotermes darwiniensis* vẫn giữ một phần các gen này và tạo tinh trùng đa roi (khoảng 100 roi) có khả năng vận động yếu, còn toàn bộ các nhánh mối còn lại đều tiến hóa hoàn toàn thành **tinh trùng không roi bất động**, khóa chặt không thể đảo ngược chế độ một vợ một chồng nghiêm ngặt ở cấp di truyền và sinh lý<sup>[22]</sup>.

### 2.4 Gen trường thọ, sửa chữa DNA và phòng vệ chống yếu tố chuyển vị

Về cơ chế hệ gen chống lão hóa ở mối vua và mối chúa sống lâu, ngoài biểu hiện cao của hệ thống chống oxy hóa (superoxide dismutase, catalase, peroxiredoxin), các nghiên cứu trên mối bậc cao như *Macrotermes bellicosus* cho thấy cá thể sinh sản duy trì biểu hiện soma rất cao của **các gen con đường piRNA (như** ***piwi*** **và** ***ago3*** **)** cùng gen sửa chữa DNA, qua đó ức chế mạnh tổn thương hệ gen do kích hoạt yếu tố chuyển vị (TEs) trong suốt vòng đời kéo dài hơn một đến hai thập kỷ; trái lại, mối thợ lớn đi kiếm ăn có tuổi thọ ngắn lại xuất hiện tình trạng giải ức chế và bùng phát biểu hiện TEs rõ rệt khi già đi<sup>[28,29]</sup>.

## 3. Kiểu nhân và chuỗi chuyển đoạn nhiễm sắc thể giới tính {#sec-3}

### 3.1 Đa dạng kiểu nhân và sự thay thế nhiễm sắc thể giới tính XX/XY

Theo *Cơ sở dữ liệu kiểu nhân bộ Gián* (*Blattodea Karyotype Database*, Jankásek et al., 2021) bao phủ 229 loài và 355 quần thể bộ Gián (trong đó có **91 loài và 146 quần thể** mối), số lượng nhiễm sắc thể lưỡng bội ở mối biến thiên cực lớn, từ **2n = 22** đến **2n = 96–98** ở chi cơ sở *Mastotermes*<sup>[10]</sup>. Nhìn chung nổi bật quy luật **“biến dị ở mối bậc thấp, bảo thủ ở mối bậc cao”**: các họ mối bậc thấp như Kalotermitidae trải qua nhiều lần dung hợp/phân tách Robertsonian và chuyển đoạn bội, khiến kiểu nhân biến đổi mạnh ngay trong cùng chi hoặc cùng loài; ngược lại, Heterotermitidae/Rhinotermitidae và Termitidae cực kỳ bảo thủ, phần lớn loài ổn định quanh **2n = 42** (chủ yếu là XX/XY đơn giản hoặc phức hợp chuyển đoạn liên kết giới tính nhỏ)<sup>[9,10]</sup>.

Về cơ chế xác định giới tính, đa số gián đơn độc và *Cryptocercus* giữ hệ thống tổ tiên **XX/X0**, còn mối phổ biến tiến hóa thành **XX/XY** và các hệ thống đa nhiễm sắc thể giới tính phái sinh<sup>[10,11]</sup>. Nghiên cứu hệ gen và phiên mã so sánh của Fraser et al. (2024) phát hiện nhiễm sắc thể X của *Macrotermes natalensis* có kích thước lớn, phân hóa cao và có bù trừ liều lượng điển hình, nhưng **không tương đồng** với nhiễm sắc thể X của gián Đức (*Blattella germanica*), chứng minh đã xảy ra sự kiện **thay thế nhiễm sắc thể giới tính (sex chromosome turnover)** trong tiến hóa mối; trong khi đó, một số loài mối khác có mức phân hóa thấp hơn, có thể là các tân nhiễm sắc thể giới tính trẻ hơn về mặt tiến hóa<sup>[11]</sup>.

### 3.2 Vòng/chuỗi chuyển đoạn liên kết giới tính trong giảm phân ở cá thể đực và tranh luận lý thuyết

Đặc trưng tế bào di truyền học độc đáo nhất ở mối là sự phổ biến trong giảm phân ở cá thể đực của **các phức hợp chuyển đoạn tương hỗ liên kết giới tính vĩnh viễn (sex-linked translocation rings/chains hay permanent segmental interchange complexes)**. Được Syren và Luykx phát hiện lần đầu năm 1977 ở *Incisitermes schwarzi*<sup>[6]</sup>, cấu trúc này sau đó được xác nhận lặp đi lặp lại ở *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes* cùng nhiều dòng mối Australia, châu Âu và Tân Nhiệt đới như kết quả của nhiều lần tiến hóa độc lập<sup>[7,9,10]</sup>.

Cơ chế tế bào di truyền và hệ quả di truyền gồm:

- **Mở rộng dây chuyền đa nhiễm sắc thể giới tính**: Khi một nhiễm sắc thể thường chuyển đoạn tương hỗ với nhiễm sắc thể X hoặc Y, nó được đưa vào hệ thống liên kết giới tính, hình thành các hệ đa nhiễm sắc thể giới tính như X<sub>1</sub>X<sub>2</sub>Y hoặc X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub><sup>[10]</sup>. Qua nhiều vòng chuyển đoạn tích lũy, ở kỳ giữa I giảm phân đực của các loài cực đoan như *Incisitermes schwarzi*, nhiễm sắc thể không còn ghép cặp từng đôi mà nối đầu-đuôi thành đa thể dạng vòng hoặc chuỗi khổng lồ gồm **12, 14 thậm chí hơn 16 nhiễm sắc thể** — gắn gần một nửa hệ gen vào vùng xác định giới tính<sup>[6,8]</sup>.

- **Phân ly xen kẽ và “dị hợp tử chuyển đoạn vĩnh viễn”**: Khi giảm phân ở con đực, vòng/chuỗi chuyển đoạn thực hiện **phân ly xen kẽ (alternate segregation)** rất trật tự, kéo toàn bộ nhóm X về một cực và toàn bộ nhóm Y về cực kia, tạo ra hai loại giao tử cân bằng (chỉ gồm nhóm X hoặc chỉ gồm nhóm Y). Luykx (1981) đã xác minh trực tiếp kiểu di truyền gắn với dị hợp tử chuyển đoạn này bằng các locus esterase liên kết giới tính<sup>[8]</sup>, về chức năng rất giống hiện tượng dị hợp tử chuyển đoạn vĩnh viễn ở chi thực vật *Oenothera*.

- **Tranh luận lý thuyết: động lực khởi sinh tính xã hội thật hay sản phẩm phụ của giao phối cận huyết?** Phát hiện này từng khơi mào cuộc tranh luận kéo dài hàng thập kỷ. Luykx & Syren (1979) và Lacy (1980) đề xuất **“giả thuyết bất đối xứng quan hệ họ hàng liên kết giới tính”**: vì nhiều nhiễm sắc thể thường liên kết với nhiễm sắc thể giới tính, con đực truyền trọn bộ gen liên kết Y cho mọi con trai và trọn bộ liên kết X cho mọi con gái, tạo ra mức độ họ hàng giữa anh chị em cùng giới cao hơn khác giới ở mối lưỡng bội (tương tự đơn-lưỡng bội ở bộ Cánh màng), có thể đã thúc đẩy tính xã hội thật<sup>[7,30]</sup>. Tuy nhiên, các phân tích phát sinh chủng loại và mô hình lý thuyết sau đó (Crozier & Luykx 1985; Roisin 2001) đã bác bỏ mạnh mẽ: thứ nhất, các chuỗi chuyển đoạn lớn phân bố rải rác trên cây phát sinh như các đặc điểm phái sinh độc lập chứ không phải trạng thái tổ tiên của toàn bộ mối cơ sở; thứ hai, tăng quan hệ họ hàng cùng giới đồng thời làm giảm quan hệ với anh chị em khác giới, khó có thể thúc đẩy hành vi vị tha rộng khắp trong đàn nơi cả hai giới đều làm mối thợ và mối lính<sup>[31]</sup>. Đồng thuận hiện nay cho rằng chuỗi chuyển đoạn không phải động lực ban đầu của tính xã hội thật, mà là **sự thích nghi thứ cấp sau giao phối cận huyết giữa anh chị em thường xuyên** (thông qua mối sinh sản bổ sung) — khóa cố định trạng thái dị hợp tử vĩnh viễn trên các đoạn hệ gen lớn ở con đực qua nhiều thế hệ để giảm thiểu suy thoái cận huyết<sup>[6,8,31]</sup>.

(Lưu ý: Ngoài chuyển đoạn nhiễm sắc thể, mối còn nhiều lần tiến hóa độc lập hệ thống kế vị mối chúa bằng trinh sản có điều kiện [AQS]; xem chương Cấu trúc đàn, đẳng cấp và vòng đời<sup>[12]</sup>.)

## 4. Di truyền biểu sinh, điều hòa không mã hóa và kiểm chứng chức năng bằng RNAi {#sec-4}

### 4.1 Mức methyl hóa DNA CpG nội gen cao hiếm thấy ở côn trùng và ghép nối thay thế

Mức độ bảo tồn hệ thống methyl hóa DNA biến thiên rất lớn trong lớp Côn trùng. Ruồi giấm *Drosophila melanogaster* đã mất các methyltransferase kinh điển *Dnmt1* và *Dnmt3* và hầu như không có methyl hóa CpG trên thân gen; trái lại, mối bảo tồn nguyên vẹn hệ enzyme *Dnmt1*/*Dnmt3* và sở hữu một trong những mức **methyl hóa DNA CpG nội gen (intragenic)** cao nhất từng biết ở côn trùng<sup>[13,14]</sup>:

- **Phổ biến và bảo tồn về mặt tiến hóa**: Glastad et al. (2013) ghi nhận tín hiệu methyl hóa CpG mạnh ở các gen biểu hiện của *Reticulitermes flavipes* và *Coptotermes formosanus*, ưu tiên nhắm vào các gen giữ nhà biểu hiện cao rộng rãi và bảo tồn tiến hóa<sup>[13]</sup>. Phân tích hệ gen *Cryptocercus* năm 2026 chứng minh mô hình methyl hóa CpG hai đỉnh trên thân gen này đã được thiết lập từ dòng chị em *Cryptocercus*<sup>[26]</sup>.

- **Methyl hóa khác biệt đặc thù đẳng cấp/giới tính gắn kết với ghép nối thay thế**: Giải trình tự bisulfite toàn hệ gen ở *Zootermopsis nevadensis* (Terrapon et al., 2014; Glastad et al., 2016) xác nhận mức methyl hóa thân gen rất cao cùng các vùng methyl hóa khác biệt (DMR) rõ rệt giữa các đẳng cấp và giới tính<sup>[1,14]</sup>. Quan trọng hơn, các gen có methyl hóa khác biệt theo đẳng cấp dễ xảy ra **ghép nối thay thế (alternative splicing)** hơn đáng kể và làm giàu các chức năng điều hòa phát triển, vị trí gắn yếu tố phiên mã và đặc trưng điều hòa microRNA — cho thấy methyl hóa DNA tinh chỉnh các đồng dạng bản sao theo đẳng cấp chủ yếu bằng cách phối hợp điều hòa ghép nối thay thế exon<sup>[1,14]</sup>.

### 4.2 Trục điều hòa hormone – dinh dưỡng và kiểm chứng chức năng gen bằng RNAi

Cùng với sự hoàn thiện của kỹ thuật vi tiêm và cho ăn RNA sợi kép (dsRNA) ở mối, các nhà nghiên cứu đã dùng **can thiệp RNA (RNAi)** để làm bất hoạt trực tiếp các gen ứng viên chủ chốt, xác minh nhân quả vai trò của hormone trẻ hóa (JH) và con đường biến thái bảo tồn MEKRE93<sup>[16,17]</sup>, hormone lột xác (20E), cảm nhận dinh dưỡng và xác định giới tính trong phân hóa đẳng cấp:

| Gen / Con đường mục tiêu | Loài nghiên cứu | Vai trò sinh lý / điều hòa | Kiểu hình làm câm bằng RNAi và kết luận thực nghiệm | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Protein dự trữ hexamerin (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | Protein dự trữ do JH cảm ứng, đóng vai trò phanh ức chế phân hóa mối lính | Làm câm *Hex-1*/*Hex-2* khiến tỷ lệ mối thợ chuyển hóa thành mối lính tăng vọt, xác nhận cơ chế “duy trì hiện trạng” bảo đảm tỷ lệ lao động mối thợ cao | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| Gen thụ thể JH (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | Thụ thể nhân của hormone trẻ hóa (khởi điểm con đường MEKRE93) | Làm giảm biểu hiện *Met* ức chế mạnh sự hình thái hóa đặc thù của mối lính (cản trở kéo dài hàm trên và phì đại vỏ đầu), chứng minh JH tác động trực tiếp qua *Met* | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| Con đường tín hiệu hormone lột xác | *Zootermopsis nevadensis* | Điều hòa xuôi dòng của 20-hydroxyecdysone (20E) | Can thiệp tín hiệu 20E làm chặn quá trình hóa cứng vỏ đầu và lắng đọng sắc tố đặc trưng của mối lính, chứng tỏ JH và 20E hiệp đồng hoàn thiện hình thái và biểu bì mối lính | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| Các gen con đường tín hiệu TGF-β | *Zootermopsis nevadensis* | Cầu nối giữa tín hiệu dinh dưỡng và phát triển/tăng trưởng | Biểu hiện cao ở đầu trước khi lột xác thành tiền lính; làm câm bằng RNAi gây tỷ lệ chết cao hoặc chặn lột xác tiền lính do JH cảm ứng, xác nhận vai trò trung gian chuyển tín hiệu hormone sang lột xác đẳng cấp | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| Gen urate oxidase (*RsUAOX*) | *Reticulitermes speratus* | Enzyme xúc tác tái chế nitơ từ acid uric đặc thù ở đẳng cấp hoàng gia | Làm câm *RsUAOX* làm suy giảm rõ rệt khả năng đẻ trứng và sinh sản của mối chúa trưởng thành, xác nhận thế độc quyền chuyển hóa tái chế nitơ của hoàng gia nâng đỡ sức sinh sản cao | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| Gen xác định giới tính *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | Yếu tố phiên mã phân hóa giới tính biểu hiện đặc thù ở cá thể đực | Kết hợp làm câm dsRNA và dự đoán vị trí gắn đã xác định các gen đích liên quan đến sinh tinh và trường thọ ở con đực do *RsDsx* điều hòa (bao gồm các ứng viên như *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

Ngoài ra, về tiến hóa **vitellogenin (Vg)**, Yaguchi et al. (2023) phát hiện 4 gen *Vg* của *Reticulitermes speratus* tách thành hai nhánh *RsVg1–3* và *RsVg4*: *RsVg1–3* biểu hiện cao ở mối chúa sinh sản mạnh, còn *RsVg4* lại biểu hiện cao chuyên biệt ở đầu và thể mỡ bụng của mối thợ bất thụ, thiếu trùng và mối cánh, minh họa sự tân chức năng hóa sau lặp gen hướng tới vai trò của đẳng cấp không sinh sản<sup>[19]</sup>. Korb et al. (2021) khái quát mô-đun tái cấu trúc xuôi dòng giúp tách rời tuổi thọ và sức sinh sản ở côn trùng xã hội thành **mạng lưới TI-J-LiFe (TOR/IIS–JH–Lifespan and Fecundity)**<sup>[18]</sup>.

## 5. Tiến hóa kích thước hệ gen, động lực yếu tố chuyển vị và phân tích chuyển gen ngang {#sec-5}

### 5.1 Tinh giản hệ gen cùng sự bùng nổ và thanh lọc yếu tố chuyển vị (TEs)

Đặt gián sống đơn độc (*Blattella germanica* ~2,0 Gb; *Blatta orientalis* ~2,88 Gb) cạnh mối hiện sinh (**0,48–1,71 Gb**, trung bình ~0,87 Gb) và nhóm chị em *Cryptocercus* (0,82–1,19 Gb) cho thấy hai quy luật tiến hóa kích thước hệ gen rõ rệt<sup>[1,2,3,24,26]</sup>:

1. **Tinh giản tổng thể khi chuyển sang ăn gỗ và sống xã hội**: Hệ gen của mối và *Cryptocercus* nhìn chung nhỏ hơn một nửa so với gián ăn tạp sống đơn độc, phản ánh sự thu hẹp họ gen và tinh giản hệ gen đi kèm với chuyên hóa thức ăn và làm tổ kín đáo<sup>[22,26]</sup>.

2. **Biến động hai chiều do yếu tố chuyển vị dẫn dắt bên trong nhóm mối**: Trong nội bộ Isoptera, kích thước hệ gen vẫn biến thiên hơn ba lần (từ ~0,48–0,56 Gb ở *Zootermopsis nevadensis* đến >1,7 Gb ở một số mối bậc cao ăn đất)<sup>[24]</sup>. Phân tích hồi quy trên 47 hệ gen Blattodea của Liu et al. (2025) chứng minh **tỷ lệ yếu tố chuyển vị (TEs) giải thích 90,9% biến thiên kích thước hệ gen ở mối (R**<sup>2</sup> **= 0,909, p < 10**<sup>-6</sup>**)**, và các nhánh phái sinh của họ Termitidae (trừ các phân họ cơ sở như Macrotermitinae) đã trải qua sự mở rộng rõ rệt về kích thước hệ gen và số lượng gen cùng với sự xuất hiện của tập tính ăn đất<sup>[24]</sup>. Đồng thời, các nghiên cứu đọc dài chất lượng cao của Post et al. (2023) và Qiu et al. (2023) cho thấy độ phong phú của TEs tương quan nghịch với mức methyl hóa DNA và biến động đặc thù theo dòng, gợi ý một “cuộc chạy đua vũ trang” liên tục giữa sự bành trướng của TEs và cơ chế ức chế biểu sinh<sup>[29,37]</sup>.

### 5.2 Bằng chứng và phân định về chuyển gen ngang (HGT)

Trong bối cảnh mối phụ thuộc sâu sắc vào tiêu hóa vi sinh vật, giới học thuật từ lâu đã quan tâm đến vai trò của **chuyển gen ngang (Horizontal Gene Transfer, HGT)** trong tiến hóa hệ gen mối. Bằng chứng phân tử hiện nay đòi hỏi phân biệt rạch ròi giữa **hệ gen vật chủ mối** và **hệ gen của động vật nguyên sinh/vi khuẩn cộng sinh đường ruột**:

- **Cellulase GHF9 nội sinh của vật chủ KHÔNG phải là HGT từ vi khuẩn**: Khi enzyme endo-β-1,4-glucanase GHF9 do chính mối mã hóa được phát hiện năm 1998, từng có giả thuyết cho rằng nó bắt nguồn từ HGT của vi khuẩn đường ruột. Tuy nhiên, phân tích phát sinh chủng loại trên động vật đối xứng hai bên của Lo, Watanabe và Sugimura (2003) đã bác bỏ dứt khoát: cellulase GHF9 của mối, gián, giáp xác thậm chí thân mềm tụ thành một nhánh đơn phát sinh và giữ nguyên cấu trúc intron/exon điển hình của sinh vật nhân thực, chứng minh đây là **gen nội sinh cổ xưa có từ tổ tiên chung của động vật đối xứng hai bên**, không phải sản phẩm HGT từ vi khuẩn ruột<sup>[38]</sup>.

- **HGT tần suất cao diễn ra bên trong hệ vi sinh vật cộng sinh đường ruột**: Trái ngược hoàn toàn với sự bảo thủ của hệ gen vật chủ, HGT thực sự diễn ra phong phú giữa các vi sinh vật cộng sinh ruột sau. Chẳng hạn, trong các gen cellulase của trùng roi kỵ khí ruột sau (như ngành Parabasalia) ở mối bậc thấp, một số họ glycoside hydrolase (như các dòng GHF5, GHF7) cung cấp bằng chứng về sự chuyển gen từ sinh vật nhân sơ sang trùng roi nhân thực hoặc giữa các nhánh vi khuẩn ruột; còn ở mối bậc cao ăn gỗ *Nasutitermes takasagoensis*, Tokuda et al. (2018) cũng chứng minh một phần gen xylanase GH11 ở xoắn khuẩn phân giải xylan (*Treponema*) có nguồn gốc HGT từ ngành Fibrobacteres và Firmicutes<sup>[39]</sup>. Do đó, khi bàn về HGT trong hệ tiêu hóa của mối, sân khấu chính nằm ở **quần xã vi sinh vật ruột sau (trùng roi và vi khuẩn)** chứ không phải bản thân hệ gen nhân của vật chủ mối.

## 6. Tài liệu tham khảo {#sec-6}

<sup>[1]</sup>Terrapon, N., Li, C., Robertson, H. M., et al. (2014). Molecular traces of alternative social organization in a termite genome. *Nature Communications*, 5, 3636. https://doi.org/10.1038/ncomms4636

<sup>[2]</sup>Poulsen, M., Hu, H., Li, C., Chen, Z., Xu, L., Otani, S., Nygaard, S., Nobre, T., et al. (2014). Complementary symbiont contributions to plant decomposition in a fungus-farming termite. *Proceedings of the National Academy of Sciences*, 111(40), 14500–14505. https://doi.org/10.1073/pnas.1319718111

<sup>[3]</sup>Harrison, M. C., Jongepier, E., Robertson, H. M., et al. (2018). Hemimetabolous genomes reveal molecular basis of termite eusociality. *Nature Ecology & Evolution*, 2(3), 557–566. https://doi.org/10.1038/s41559-017-0459-1

<sup>[4]</sup>Itakura, S., Yoshikawa, Y., Togami, Y., & Umezawa, K. (2020). Draft genome sequence of the termite, *Coptotermes formosanus*: Genetic insights into the pyruvate dehydrogenase complex of the termite. *Journal of Asia-Pacific Entomology*, 23(3), 666–674. https://doi.org/10.1016/j.aspen.2020.05.004

<sup>[5]</sup>Shigenobu, S., Hayashi, Y., Watanabe, D., et al. (2022). Genomic and transcriptomic analyses of the subterranean termite *Reticulitermes speratus*: Gene duplication facilitates social evolution. *Proceedings of the National Academy of Sciences*, 119(3), e2110361119. https://doi.org/10.1073/pnas.2110361119

<sup>[6]</sup>Syren, R. M., & Luykx, P. (1977). Permanent segmental interchange complex in the termite *Incisitermes schwarzi*. *Nature*, 266, 167–168. https://doi.org/10.1038/266167a0

<sup>[7]</sup>Luykx, P., & Syren, R. M. (1979). The cytogenetics of *Incisitermes schwarzi* and other Florida termites. *Sociobiology*, 4(3), 191–209.

<sup>[8]</sup>Luykx, P. (1981). A sex-linked esterase locus and translocation heterozygosity in a termite. *Heredity*, 46, 315–320. https://doi.org/10.1038/hdy.1981.43

<sup>[9]</sup>Bergamaschi, S., Dawes-Gromadzki, T. Z., Scali, V., Marini, M., & Mantovani, B. (2007). Karyology, mitochondrial DNA and the phylogeny of Australian termites. *Chromosome Research*, 15(6), 735–753. https://doi.org/10.1007/s10577-007-1158-6

<sup>[10]</sup>Jankásek, M., Kotyková Varadínová, Z., & Šťáhlavský, F. (2021). Blattodea Karyotype Database. *European Journal of Entomology*, 118, 192–199. https://doi.org/10.14411/eje.2021.020

<sup>[11]</sup>Fraser, R., Moraa, R., Djolai, A., et al. (2024). Evidence for a Novel X Chromosome in Termites. *Genome Biology and Evolution*, 16(12), evae265. https://doi.org/10.1093/gbe/evae265

<sup>[12]</sup>Matsuura, K., Vargo, E. L., Kawatsu, K., Labadie, P. E., Nakano, H., Yashiro, T., & Tsuji, K. (2009). Queen succession through asexual reproduction in termites. *Science*, 323(5922), 1687. https://doi.org/10.1126/science.1169702

<sup>[13]</sup>Glastad, K. M., Hunt, B. G., & Goodisman, M. A. D. (2013). Evidence of a conserved functional role for DNA methylation in termites. *Insect Molecular Biology*, 22(2), 143–154. https://doi.org/10.1111/imb.12010

<sup>[14]</sup>Glastad, K. M., Gokhale, K., Liebig, J., & Goodisman, M. A. D. (2016). The caste- and sex-specific DNA methylome of the termite *Zootermopsis nevadensis*. *Scientific Reports*, 6, 37110. https://doi.org/10.1038/srep37110

<sup>[15]</sup>Zhou, X., Oi, F. M., & Scharf, M. E. (2006). Social exploitation of hexamerin: RNAi reveals a major caste-regulatory factor in termites. *Proceedings of the National Academy of Sciences*, 103(12), 4499–4504. https://doi.org/10.1073/pnas.0508866103

<sup>[16]</sup>Korb, J. (2015). Juvenile hormone: A central regulator of termite caste polyphenism. *Advances in Insect Physiology*, 48, 131–161. https://doi.org/10.1016/bs.aiip.2014.12.004

<sup>[17]</sup>Korb, J., & Bellés, X. (2017). Juvenile hormone and hemimetabolous eusociality: a comparison of cockroaches with termites. *Current Opinion in Insect Science*, 22, 109–116. https://doi.org/10.1016/j.cois.2017.06.002

<sup>[18]</sup>Korb, J., Meusemann, K., Aumer, D., et al. (2021). Comparative transcriptomic analysis of the mechanisms underpinning ageing and fecundity in social insects. *Philosophical Transactions of the Royal Society B: Biological Sciences*, 376(1823), 20190728. https://doi.org/10.1098/rstb.2019.0728

<sup>[19]</sup>Yaguchi, H., Suzuki, S., Kanasaki, N., et al. (2023). Evolution and functionalization of vitellogenin genes in the termite *Reticulitermes speratus*. *Journal of Experimental Zoology Part B: Molecular and Developmental Evolution*, 340(1), 40–51. https://doi.org/10.1002/jez.b.23141

<sup>[20]</sup>Korb, J., Poulsen, M., Hu, H., et al. (2015). A genomic comparison of two termites with different social complexity. *Frontiers in Genetics*, 6, 9. https://doi.org/10.3389/fgene.2015.00009

<sup>[21]</sup>He, S., Sieksmeyer, T., Che, Y., et al. (2021). Evidence for reduced immune gene diversity and activity during the evolution of termites. *Proceedings of the Royal Society B: Biological Sciences*, 288(1951), 20203168. https://doi.org/10.1098/rspb.2020.3168

<sup>[22]</sup>Cui, Y., Liu, F., Yuan, D., Liao, M., Li, Z., Luan, Y.-X., Yu, S., Zhu, K., Gao, Q., Cheng, Y., Fang, G., Wang, Z., Zhu, S., Xu, J., Wang, S., Sánchez Herrera, M., Huang, Q., Su, X., Wang, Z., Xiang, H., Lo, N., Boomsma, J. J., Zhan, S., & Li, S. (2026). Nutritional specialization and social evolution in woodroaches and termites. *Science*, 392(6794), eadt2178. https://doi.org/10.1126/science.adt2178

<sup>[23]</sup>Martelossi, J., Forni, G., Iannello, M., Savojardo, C., Martelli, P. L., Casadio, R., Mantovani, B., & Luchetti, A. (2023). Draft genome assembly of the subterranean termite *Reticulitermes lucifugus*. *Insect Molecular Biology*, 32(2), 118–131. https://doi.org/10.1111/imb.12818

<sup>[24]</sup>Liu, C., et al. (2025). Comparative genomics of 47 Blattodea genomes reveals transposable element dynamics and genome expansion in higher termites. *Nature Communications*, 16(1), 11154. https://doi.org/10.1038/s41467-025-65969-5

<sup>[25]</sup>Yue, et al. (2026). A chromosome-level genome assembly of the subterranean termite *Reticulitermes chinensis*. *Scientific Data*. https://doi.org/10.1038/s41597-026-07026-4

<sup>[26]</sup>Jones, M., Mikhailova, A. A., et al. (2026). Woodroach genomes (*Cryptocercus punctulatus* and *C. meridianus*) reveal genomic streamlining and relaxed selection predating termite eusociality. *Genome Biology and Evolution*, 18(2), evag028. https://doi.org/10.1093/gbe/evag028

<sup>[27]</sup>Robertson, H. M., Baits, R. L., Walden, K. K. O., Wada-Katsumata, A., & Schal, C. (2018). Enormous expansion of the chemosensory gene repertoire in the omnivorous German cockroach *Blattella germanica*. *Journal of Experimental Zoology Part B: Molecular and Developmental Evolution*, 330(5), 265–278. https://doi.org/10.1002/jez.b.22797

<sup>[28]</sup>Elsner, D., Meusemann, K., & Korb, J. (2018). Longevity and transposon defense, the case of termite reproductives. *Proceedings of the National Academy of Sciences*, 115(21), 5504–5509. https://doi.org/10.1073/pnas.1804046115

<sup>[29]</sup>Post, F., Bornberg-Bauer, E., Vasseur-Cognet, M., & Harrison, M. C. (2023). More efficient transposon regulation in fertile, long-lived termite queens compared to sterile workers. *Molecular Ecology*, 32(2), 369–380. https://doi.org/10.1111/mec.16753

<sup>[30]</sup>Lacy, R. C. (1980). The evolution of eusociality in termites: a haplodiploid analogy? *The American Naturalist*, 116(4), 449–451. https://doi.org/10.1086/283638

<sup>[31]</sup>Roisin, Y. (2001). Caste sex ratios, sex linkage, and the evolution of sociality in termites. *Insectes Sociaux*, 48(3), 224–230. https://doi.org/10.1007/pl00001770

<sup>[32]</sup>Masuoka, Y., Yaguchi, H., Suzuki, R., & Maekawa, K. (2015). Knockdown of the juvenile hormone receptor gene inhibits soldier-specific morphogenesis in the damp-wood termite *Zootermopsis nevadensis* (Isoptera: Archotermopsidae). *Insect Biochemistry and Molecular Biology*, 64, 25–31. https://doi.org/10.1016/j.ibmb.2015.07.013

<sup>[33]</sup>Masuoka, Y., & Maekawa, K. (2016). Ecdysone signaling regulates soldier-specific cuticular pigmentation in the termite *Zootermopsis nevadensis*. *FEBS Letters*, 590(12), 1694–1703. https://doi.org/10.1002/1873-3468.12219

<sup>[34]</sup>Masuoka, Y., Yaguchi, H., Toga, K., Shigenobu, S., & Maekawa, K. (2018). TGFβ signaling related genes are involved in hormonal mediation during termite soldier differentiation. *PLOS Genetics*, 14(4), e1007338. https://doi.org/10.1371/journal.pgen.1007338

<sup>[35]</sup>Konishi, T., Tasaki, E., Takata, M., & Matsuura, K. (2023). King- and queen-specific degradation of uric acid contributes to reproduction in termites. *Proceedings of the Royal Society B: Biological Sciences*, 290(1990), 20221942. https://doi.org/10.1098/rspb.2022.1942

<sup>[36]</sup>Fujiwara, K., Miyazaki, S., & Maekawa, K. (2024). Candidate target genes of the male-specific expressed *Doublesex* in the termite *Reticulitermes speratus*. *PLOS ONE*, 19(3), e0299900. https://doi.org/10.1371/journal.pone.0299900

<sup>[37]</sup>Qiu, B., Elsner, D., & Korb, J. (2023). High-quality long-read genome assemblies reveal evolutionary patterns of transposable elements and DNA methylation in termites. *bioRxiv*. https://doi.org/10.1101/2023.10.31.564968

<sup>[38]</sup>Lo, N., Watanabe, H., & Sugimura, M. (2003). Evidence for the presence of a cellulase gene in the last common ancestor of bilaterian animals. *Proceedings of the Royal Society of London B: Biological Sciences*, 270(Suppl. 1), S69–S72. https://doi.org/10.1098/rsbl.2003.0016

<sup>[39]</sup>Tokuda, G., Mikaelyan, A., Fukui, C., Matsuura, Y., Watanabe, H., Fujishima, M., & Brune, A. (2018). Fiber-associated spirochetes are major agents of hemicellulose degradation in the hindgut of wood-feeding higher termites. *Proceedings of the National Academy of Sciences*, 115(51), E11996–E12004. https://doi.org/10.1073/pnas.1810550115
