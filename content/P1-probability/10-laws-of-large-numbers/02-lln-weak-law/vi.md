---
title: Trung bình lặng dần
form: 2
quote: "Tôi chưa bao giờ đi lạc. Tôi chỉ đôi khi ở cách chỗ người ta đợi tôi cả trăm bến."
by: "Ông Arthur, thưa với phòng quản lý cảng"
---

Con đò lái bằng đồng xu thì không cần bản đồ, và ông Arthur cũng chưa bao giờ thấy thiếu bản đồ. Đêm nào sương đủ mỏng, đến chín giờ ông cầm lái thay cho người lái đò đang ngủ, rồi qua vịnh mười chuyến cho tới sáng. Ban đêm không ai được lên bờ, nên ghé vào bến nào cũng chẳng quan trọng lắm.

Hai bờ vịnh đều có bến, bến nọ cách bến kia đều nhau, đánh số từ giữa ra: 1, 2, 3 về bên phải và −1, −2, −3 về bên trái. Trước mỗi chuyến ông tung đồng xu. Chuyến nào đò cũng sang bờ bên kia. Ngửa thì nhích một bến về bên phải, sấp thì nhích một bến về bên trái.

![Hình 1. Mười hai chuyến đầu tiên. Số của bến bằng số lần ngửa trừ số lần sấp. Đò ở bến 0, rồi lần lượt ghé −1, 0, 1, 2, 1, 0, 1, 2, 1, 0, 1, 0.](figs/01-vi.svg)

Ông đã làm thế suốt một nghìn đêm, và lần tung nào cũng được ghi vào sổ nhật ký của con đò. Buổi sáng sau đêm thả neo, Alice và Oliver xin ông cho xem sổ. (Cuốn sổ thật đã hai lần rơi xuống nước. Những con số in ở đây là do máy tính tung giúp một đồng xu cân đối, với số khởi đầu là 1713.)

## Một cuốn sổ, hai câu hỏi

"Sau chừng ấy chuyến thì đò ở đâu?" cậu bé Oliver hỏi. "Trong đó có bao nhiêu lần ngửa?" cô bé Alice hỏi. Hai bạn cứ ngỡ mình hỏi cùng một câu.

| Số chuyến | Số lần ngửa | Tỉ lệ ngửa | Bến |
|---:|---:|---:|---:|
| 10 | 5 | 0,5000 | 0 |
| 100 | 59 | 0,5900 | 18 |
| 1000 | 502 | 0,5020 | 4 |
| 10 000 | 5043 | 0,5043 | 86 |

Hai cột cuối mỗi cột một tính. Bến thì lúc xa lúc gần, có đêm đò ở cách bến giữa tới 163 bến. Tỉ lệ thì lúc đầu nhảy những bước dài, sau lặng dần và ở gần một nửa.

![Hình 2. Cùng mười nghìn lần tung, hỏi theo hai cách. Phía trên, số của bến đi lang thang. Phía dưới, tỉ lệ ngửa lặng dần.](figs/02-vi.svg)

## Đã đến lượt mặt sấp chưa?

Oliver có ngay lời giải thích. Sau 100 chuyến có 59 lần ngửa, tức là thừa 9 lần. Về sau tỉ lệ gần bằng một nửa. Vậy hẳn đồng xu đã trả nợ bằng những lần sấp, và ai chịu chờ vài lần ngửa liên tiếp rồi mới đặt cược vào mặt sấp thì sẽ có lợi. Cậu cược một buổi rửa bát.

::: {.verse}
**Đồng xu không có sổ nợ**

| Ba lần ngửa liên tiếp,
| Oliver gật đầu:
| "Lần này thì phải sấp,
| Đồng xu nợ đã lâu."
|
| Đồng xu không có mắt,
| Chẳng sổ nợ nào ghi,
| Lộn ba vòng trong gió
| Rồi rơi, chẳng nhớ gì.
|
| Cậu lật dò cả sổ
| Những lần tung tiếp sau:
| Ngửa chỉ hơn ba vạch,
| Nợ nần chẳng thấy đâu.
:::

Cuốn sổ có thể phân xử. Trong sổ có 1245 chỗ mà ba lần ngửa đi liền nhau và sau đó còn một lần tung nữa. Lần tung tiếp theo ấy ngửa 624 lần và sấp 621 lần.

![Hình 3. Lần tung đến ngay sau ba lần ngửa liên tiếp. Ngửa hay sấp cũng chẳng để ý chuyện đã qua.](figs/03-vi.svg)

Điều này không chứng minh được rằng đồng xu không có trí nhớ. Đó là điều ta giả thiết: các lần tung **độc lập** với nhau, nghĩa là những gì đã rơi không cho biết gì về lần sắp rơi. Trong sổ, ta chưa thấy gì trái với giả thiết ấy.

Vậy tỉ lệ trở về gần một nửa bằng cách nào, nếu chẳng có gì được bù? Alice thử cho đồng xu một tương lai không nợ nần. Giả sử kể từ chuyến 101 trở đi, ngửa và sấp ra đúng bằng nhau. Chín lần ngửa thừa vẫn còn nguyên đó.

![Hình 4. Chín lần ngửa thừa không hề bị lấy đi. Chúng chỉ trở thành một phần nhỏ hơn của một số lớn hơn. Ở hàng cuối, phần ấy mỏng đến mức không nhìn thấy.](figs/04-vi.svg)

Sau 1000 chuyến, tỉ lệ là $\frac{59+450}{1000}=0{,}509$. Sau 10 000 chuyến là $\frac{59+4950}{10\,000}=0{,}5009$. Phần thừa vẫn còn đó, chỉ loãng ra, như một thìa si-rô trong chiếc bình cứ được rót thêm nước.

## Lệch chừng bao xa?

Thật ra những lần tung về sau lại sinh ra những phần thừa mới, lúc thừa ngửa, lúc thừa sấp. Câu hỏi là phần thừa lớn nhanh hơn, hay số lần tung lớn nhanh hơn.

Ta viết $1$ cho ngửa và $0$ cho sấp. Trung bình của một lần tung là $\frac12$, và cả hai kết quả đều cách trung bình $\frac12$. Vậy phương sai của một lần tung, tức là trung bình của bình phương độ lệch, bằng $\frac14$. Với các lần tung độc lập, phương sai cộng được với nhau, như ở Chương 4, nên số lần ngửa trong $n$ lần tung có phương sai $\frac n4$. Căn bậc hai của số ấy, $\frac{\sqrt n}2$, là độ lệch chuẩn ở Chương 4. Ở đây ta gọi nó là **độ lệch thường gặp**. Với 100 lần tung, nó là $5$ lần ngửa. Muốn có tỉ lệ, ta chia số lần ngửa cho $n$, và độ lệch cũng bị chia cho $n$. Còn lại $\frac1{2\sqrt n}$.

| Số lần tung | Độ lệch thường gặp của số lần ngửa | Độ lệch thường gặp của tỉ lệ |
|---:|---:|---:|
| 100 | 5 | 0,05 |
| 10 000 | 50 | 0,005 |
| 1 000 000 | 500 | 0,0005 |

Tung nhiều gấp trăm lần thì số lần ngửa lệch xa gấp mười lần, còn tỉ lệ lệch ít đi mười lần. Số của bến là số lần ngửa trừ số lần sấp. Đổi một lần sấp thành ngửa thì số ấy tăng thêm 2, nên bến lệch xa gấp đôi số lần ngửa: thường chừng 10 bến sau 100 chuyến và 100 bến sau 10 000 chuyến. Cột giữa cho biết vì sao đò đi lạc, cột cuối cho biết vì sao tỉ lệ lặng dần. Và muốn tỉ lệ tới gần hơn mười lần thì phải tung nhiều gấp trăm lần.

![Hình 5. Xác suất của từng tỉ lệ ngửa sau 10, 100 và 1000 lần tung một đồng xu cân đối. Các cột trong mỗi hàng cộng lại bằng 1. Hàng nào cũng được vẽ cao như nhau, nên chỉ so sánh bề rộng.](figs/05-vi.svg)

## Luật số lớn

Bây giờ Alice có thể hứa. Lời hứa của Chebyshev ở truyện 4.6 nói rằng xác suất để một số cách trung bình của nó ít nhất $d$ không vượt quá phương sai chia cho $d^2$. Tỉ lệ ngửa có phương sai $\frac1{4n}$, tức là bình phương của độ lệch thường gặp. Vậy xác suất để tỉ lệ ngửa cách một nửa ít nhất $d$ không vượt quá

$$\frac1{4n\,d^2}$$

Chọn $d=0{,}1$. Với 100 lần tung, lời hứa là $\frac14$, với 1000 lần là $\frac1{40}$, với 10 000 lần là $\frac1{400}$. Với $d=0{,}01$, ba số ấy là 25, $\frac52$ và $\frac14$. Lời hứa lớn hơn 1 thì chẳng nói lên điều gì, nhưng lời hứa này rồi cũng tiến tới $0$, chỉ muộn hơn. Với $d$ nào cũng vậy. Đây chính là điều Alice đã đòi ở ngọn đèn trong truyện 10.1: vào một lúc thật muộn, gần như chắc chắn là ở gần. Tỉ lệ ngửa hội tụ theo xác suất tới $\frac12$.

![Hình 6. Tỉ lệ ngửa trong sổ, và dải rộng hai lần độ lệch thường gặp ở hai bên một nửa. Trên trục ngang, mỗi vạch có số chuyến gấp mười lần vạch trước.](figs/06-vi.svg)

Lập luận trên không chỉ đúng cho đồng xu. Hãy lấy những số $X_1,X_2,\dots$ bất kỳ, độc lập và cùng phân phối, có trung bình $m$ và phương sai $s^2$: mặt xúc xắc, cân nặng của bưu kiện, số phút chờ ấm nước reo. Trung bình cộng của $n$ số ấy có kỳ vọng $m$ và phương sai $\frac{s^2}n$, nên xác suất để nó cách $m$ ít nhất $d$ không vượt quá $\frac{s^2}{n\,d^2}$. Đó là **luật yếu số lớn**: trung bình cộng của $n$ trường hợp độc lập, cùng phân phối, hội tụ theo xác suất tới kỳ vọng của một trường hợp. (Kỳ vọng là tên trong sách của trung bình lý thuyết, tính bằng xác suất chứ không bằng cuốn sổ.)

## Hai cách làm hỏng luật

Oliver phải rửa bát, và để đỡ mất thì giờ, cậu chép. Đêm hôm sau cậu tung một lần, được mặt ngửa, rồi ghi ngửa vào tất cả các hàng còn lại. Tỉ lệ của cậu là $1$ sau mười chuyến, sau một nghìn chuyến, và mãi mãi. Xét riêng từng hàng thì vẫn công bằng như trước, nhưng các hàng không còn độc lập, và một nghìn bản chép không biết gì nhiều hơn một lần tung.

Cách thứ hai khó thấy hơn, vì ở đây mọi thứ đều độc lập. Trên con đò đang neo có treo một chiếc đèn lồng nhỏ, cách bờ biển thẳng tắp 100 mét. Người ta xoay đèn, và đèn dừng lại theo một hướng ngẫu nhiên về phía bờ, các hướng có khả năng như nhau. Ta ghi lại chỗ ánh đèn chạm vào bờ. Ngay trước mặt là $0$, bên phải là số dương, và $1$ ứng với 100 mét.

![Hình 7. Chín hướng cách đều nhau về góc. Tia sáng đi gần như dọc theo bờ thì chạm bờ ở rất xa.](figs/07-vi.svg)

Một nửa số vệt sáng nằm giữa $-1$ và $1$. Nhưng những vệt còn lại có thể nằm rất xa:

| Khoảng cách của vệt sáng, tính cả hai phía | Xác suất | Góp vào khoảng cách trung bình ít nhất |
|---|---:|---:|
| từ 10 đến 20 | 0,0316 | 10 × 0,0316, khoảng 0,32 |
| từ 100 đến 200 | 0,00318 | 100 × 0,00318, khoảng 0,32 |
| từ 1000 đến 2000 | 0,000318 | 1000 × 0,000318, khoảng 0,32 |

Bảng này kéo dài mãi, và hàng nào cũng góp thêm chừng $0{,}32$. Vậy khoảng cách trung bình là vô hạn. Nhưng bên trái và bên phải có bù nhau để vị trí vệt sáng có trung bình $0$ không? Riêng mỗi bên đã là vô hạn, mà vô hạn trừ vô hạn thì không ra số nào cả: kết quả tùy vào cách đếm. Đếm ra hai bên xa bằng nhau thì được $0$. Đếm bên phải luôn xa gấp đôi bên trái thì được chừng $0{,}22$. Vậy vị trí vệt sáng không có kỳ vọng, và trung bình cộng chẳng có nơi nào để tiến tới. Thậm chí trung bình cộng của $n$ vệt sáng có phân phối y hệt phân phối của một vệt. Điều này ta tạm công nhận; lý do nằm ở mục 11.6 của Math3 Handbook.

![Hình 8. Hai trung bình cộng qua 10 000 trường hợp, do máy tính tạo ra với số khởi đầu cố định. Xúc xắc thì lặng dần. Đèn lồng thì chỉ một vệt sáng cũng đủ hất cả đường đi chỗ khác.](figs/08-vi.svg)

Không có kỳ vọng thì luật chẳng có số nào để chỉ tới. Còn đã có kỳ vọng thì luật luôn đúng: Khinchin đã chứng minh rằng ngay cả khi phương sai vô hạn cũng vậy. Điều này ta cũng tạm công nhận; chứng minh nằm trong phần bài tập Chương 10 của Math3 Handbook.

## Con đường đã đi

![Hình 9. Từ những lần tung đến luật số lớn. Mỗi điều kiện được ghi phía trên bước cần đến nó.](figs/09-vi.svg)

::: {.verse}
**Tỉ lệ và bến bờ**

| Con đò lạc tới phương nào,
| Đi thêm lại dễ dạt vào chốn xa.
| Đếm xem số ngửa tung ra,
| Chia cho số chuyến, thế mà lặng yên.
| Phần thừa nào có ai đền,
| Rót thêm nước mãi, vị bèn loãng đi.
| Muốn gần gấp chục, phải ghi
| Gấp trăm số chuyến, có gì rẻ đâu.
:::

Ông Arthur ưng ý với luật của mình đến nỗi gửi ngay cho phòng quản lý cảng: vào một lúc thật muộn, gần như chắc chắn là ở gần. Tờ giấy được gửi trả ngay chiều hôm ấy. Ai đó đã ghi thêm ba câu hỏi bằng mực đỏ. Muộn là bao giờ? Chắc đến đâu? Gần chừng nào?

## Bí mật toán học

> Cho $X_1,X_2,\dots$ độc lập và cùng phân phối, có kỳ vọng $\mu$ và phương sai $\sigma^2<\infty$. Đặt $\overline X_n=\dfrac{X_1+\dots+X_n}n$. Khi đó
>
> $$\mathbb E[\overline X_n]=\mu,\qquad \operatorname{Var}(\overline X_n)=\frac{\sigma^2}n .$$
>
> **Luật yếu số lớn.** Với mỗi $\varepsilon>0$:
>
> $$\mathbb P\bigl(|\overline X_n-\mu|\ge\varepsilon\bigr)\le\frac{\sigma^2}{n\varepsilon^2}\longrightarrow0 .$$
>
> Với tỉ lệ ngửa của một đồng xu thì $\sigma^2\le\frac14$, nên cận không vượt quá $\dfrac1{4n\varepsilon^2}$.
>
> **Khinchin:** không cần phương sai hữu hạn, chỉ cần có kỳ vọng $\mu$, trung bình cộng vẫn hội tụ theo xác suất.

Cách đọc các ký hiệu: $\overline X_n$, đọc là "X ngang", là trung bình cộng của $n$ số đầu tiên. Các chữ Hy Lạp là $\mu$, đọc là muy, chỉ kỳ vọng của một trường hợp (ở trên là $m$); $\sigma^2$, xích-ma bình phương, chỉ phương sai (ở trên là $s^2$); và $\varepsilon$, epsilon, chỉ khoảng cách ta định trước (ở trên là $d$). $\mathbb E$ là kỳ vọng, $\operatorname{Var}$ là phương sai của một biến ngẫu nhiên.

Vì sao đồng xu nào cũng có $\sigma^2\le\frac14$? Nếu xác suất ra ngửa là $p$ thì phương sai là $p(1-p)$, và tích này lớn nhất khi $p=\frac12$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tỉ lệ và phần thừa | Bên dưới một đường lặng, bên trên một con đò lang thang | Biết cái nào trong hai cái lặng dần |
| Đồng xu không có trí nhớ | 624 vạch và 621 vạch | Không đặt cược vào mặt "đã đến lượt" |
| Loãng ra | Thìa si-rô trong bình cứ rót thêm nước | Hiểu vì sao tỉ lệ về gần một nửa mà không ai trả nợ |
| Độ lệch thường gặp (độ lệch chuẩn) | Công gấp trăm thì lệch ít đi mười lần | Biết giá của một con số chính xác hơn |
| Luật yếu số lớn | Một lúc thật muộn, gần như chắc chắn ở gần | Tin được trung bình của nhiều trường hợp độc lập |
| Không có kỳ vọng thì không có luật | Chiếc đèn lồng trên đò | Hỏi trước xem có kỳ vọng hay không |

## Thử nghĩ xem

1. Tung một đồng xu cân đối 100 lần, được 60 lần ngửa. Trong 100 lần tiếp theo, trung bình có bao nhiêu lần ngửa?
2. Một con xúc xắc có kỳ vọng $3{,}5$ và phương sai $\frac{35}{12}$. Luật hứa gì về trung bình cộng của 600 con xúc xắc với khoảng cách $0{,}5$?
3. Alice hỏi cân nặng của cùng một hành khách một nghìn lần rồi lấy trung bình. Như thế, trung bình ấy có nhiều khả năng gần với cân nặng trung bình của mọi hành khách không?

::: {.answers}
**Lời giải.** 1. Trung bình là 50 lần. Một trăm lần đầu không ảnh hưởng gì. 2. $\frac{35/12}{600\cdot0{,}25}\approx0{,}019$. Trung bình cộng nằm giữa $3$ và $4$ với xác suất ít nhất 98 phần trăm. 3. Không. Các câu trả lời là bản chép của nhau chứ không phải những trường hợp độc lập, như cái đêm Oliver chép sổ. Cô biết rõ hơn cân nặng của một người, còn về những người khác thì vẫn chưa biết gì.
:::

## Ghi chú lịch sử

**Luật đến tay bạn đọc muộn.** Jacob Bernoulli là người chứng minh luật số lớn đầu tiên, cho những việc hoặc xảy ra hoặc không xảy ra. Ông không kịp thấy nó được in. Cuốn *Ars Conjectandi*, nghĩa là nghệ thuật phỏng đoán, ra mắt ở Basel năm 1713, tám năm sau khi ông mất, với lời tựa của người cháu là Nicolaus. Bernoulli không dừng lại ở giới hạn: ông còn hỏi bao nhiêu trường hợp thì đủ. Con đường ngắn dùng phương sai trẻ hơn. Bienaymé công bố nó năm 1853, và bài báo của Chebyshev về các giá trị trung bình ra năm 1867.

*Nguồn: MacTutor History of Mathematics, "Jacob Bernoulli" và "Pafnuty Chebyshev"; E. Seneta, "A Tricentenary history of the Law of Large Numbers", Bernoulli 19 (2013), arXiv 1309.6488.*

**Đồng xu thật có cân không?** Một nhóm nhà nghiên cứu đã tung đồng xu thật 350 757 lần và ghi lại từng kết quả. Nếu để may rủi quyết định mặt nào nằm trên trước khi tung, tỉ lệ ngửa là 0,500, và nghiên cứu đưa ra khoảng từ 0,498 đến 0,502. Nhưng đồng xu rơi về đúng mặt lúc bắt đầu hơi nhiều hơn một chút: tỉ lệ ấy là 0,508, với khoảng từ 0,506 đến 0,509. Vậy đồng xu không nhớ lần tung trước, nhưng trong tay người tung vẫn có một chút thiên vị.

*Nguồn: F. Bartoš và các đồng tác giả, "Fair coins tend to land on the same side they started", arXiv 2310.04153.*
