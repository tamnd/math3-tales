---
title: Những mặt số không có vũ công ấy
form: 2
quote: "Chìa không kẹt đâu. Nó đã nghĩ kỹ rồi, và nó nói không."
by: "Giáo sư Abel, về chiếc chìa khóa bạc"
---

Oliver đã phết bơ lên chìa khóa mà nó vẫn không chịu xoay.

Ổ khóa treo trong sảnh trường dạy nhảy có hai chiếc đĩa tròn. Đĩa bên trái để đặt một mặt số của trường, nhưng chỉ giữ những phiến đá gỡ lại được, tức là các phần tử khả nghịch. Đĩa bên phải để đặt một chiếc đồng hồ có số giờ bằng số phiến đá ấy. Chiếc chìa khóa bạc cắm vào giữa hai đĩa. Chìa xoay được nếu có một vũ công kéo được hai đĩa quay cùng nhau, mỗi giờ một phiến đá, cho đến khi mọi phần tử khả nghịch đều được ghé qua. Với cái sân 13 phiến đá, vũ công số 2 làm được: mười hai giờ đi đủ mười hai phiến, và chìa xoay êm như thể nó chỉ chờ có thế.

Một vũ công như vậy gọi là **căn nguyên thủy** modulo $n$: cấp của người ấy, tức là số bước cho đến khi về phiến số 1, bằng $\varphi(n)$, số lượng tất cả các phần tử khả nghịch.

Lần này Oliver đặt lên đĩa mặt số tám phiến đá. Các phần tử khả nghịch là 1, 3, 5 và 7, nên đồng hồ có bốn giờ. Vũ công số 3 đi từ 1 sang 3, rồi $3\cdot3=9$ lại là 1. Mới hai giờ anh đã về đến nhà, trong khi đồng hồ mới quay được nửa vòng. Vũ công số 5 và số 7 cũng thế. Đến đoạn này thì Oliver đi lấy bơ.

![Hình 1. Ổ khóa với mặt số tám phiến đá. Bên trái, vũ công số 3 về nhà sau hai bước. Bên phải, hai trong bốn giờ bỏ trống.](figs/01-vi.svg)

## Mười chín mặt số, một chiếc chìa

Bà Lennadom, bà chủ trường cao và thẳng, không ưa cảnh bơ dính vào bạc. Bà bảo hai bạn thử lần lượt mọi mặt số từ 2 đến 20 để xem rốt cuộc chiếc chìa muốn gì.

![Hình 2. Các mặt số từ 2 đến 20. Dưới mỗi số là đường đi dài nhất của một vũ công và số phần tử khả nghịch. Hai số ấy bằng nhau thì chìa xoay.](figs/02-vi.svg)

Chìa từ chối năm lần: ở 8, 12, 15, 16 và 20.

Oliver đoán rằng chìa chỉ xoay với số nguyên tố. Đúng là số nguyên tố nào cũng xoay, nhưng 4, 6, 9, 10, 14 và 18 cũng xoay nốt. Cậu lại đoán rằng chìa ghét những số có nhiều ước. Nhưng 18 có số ước bằng 12 và nhiều hơn 8. Vậy điều quyết định không phải là có bao nhiêu ước, mà là mặt số tách được thành những phần nào. Và chìa có hai lý do khác hẳn nhau để từ chối.

::: {.verse}
**Chiếc chìa ở số Tám**

| Xoay xuôi rồi lại xoay ngang,
| Thổi phù một cái, chìa càng đứng im.
| Lấy thêm nửa lạng bơ mềm,
| Phết từ chuôi xuống, chìa thêm bóng ngời.
| "Bảy, rồi Chín, đã xoay rồi,
| Tới phiên số Tám sao ngồi lì ra?"
| Chìa im, chẳng nói lời qua,
| Đứng như cột chống giữa nhà mà thôi.
:::

## Mỗi mặt số một bàn chân

Lý do thứ nhất hiện rõ ở số 15, tức là 3 nhân 5. Ở chương 1, ta đã biết rằng hai mặt số nhỏ không có ước chung nào ngoài 1 thì thay được cho một mặt số lớn: biết chỗ đứng trên mặt số 3 và chỗ đứng trên mặt số 5 là biết chỗ đứng trên mặt số 15. Vì thế, thay cho mười lăm phiến đá, vũ công có thể nhảy trên cả hai mặt số nhỏ cùng lúc, chân trái ở mặt số ba phiến, chân phải ở mặt số năm phiến. Trông hơi kỳ, nhưng đúng.

Khi nào thì về đến nhà? Khi cả hai chân đều ở nhà.

Dưới chân trái chỉ có hai phần tử khả nghịch là 1 và 2. Chậm nhất cứ hai nhịp là chân ấy về nhà. Dưới chân phải có bốn phần tử khả nghịch, và chậm nhất cứ bốn nhịp là chân ấy về nhà. Vậy sau bốn nhịp, cả hai chân đều ở nhà, dù trên lưng khâu số nào. Thế mà mười lăm phiến đá có $\varphi(15)=2\cdot4=8$ phần tử khả nghịch, nên căn nguyên thủy phải đi đủ tám bước. Không ai đi được lâu đến vậy.

![Hình 3. Vũ công số 2, một chân trên mặt số ba phiến, một chân trên mặt số năm phiến. Ở nhịp 4, cả hai chân cùng đứng trên phiến 1.](figs/03-vi.svg)

| Mặt số | Hai phần của nó | Cả hai chân ở nhà sau | Cần có |
|---:|---|---:|---:|
| 12 | 3 và 4: cứ 2 nhịp, cứ 2 nhịp | 2 | 4 |
| 15 | 3 và 5: cứ 2 nhịp, cứ 4 nhịp | 4 | 8 |
| 20 | 4 và 5: cứ 2 nhịp, cứ 4 nhịp | 4 | 8 |
| 18 | 2 và 9: nhịp nào cũng ở nhà, cứ 6 nhịp | 6 | 6 |

Hai chân về sớm quá, bởi số phần tử khả nghịch của cả hai bên đều là số chẵn. Một chân về nhà sau $2r$ nhịp, chân kia sau $2s$ nhịp, thì sau $2rs$ nhịp cả hai cùng ở nhà, trong khi cần tới $2r\cdot2s$. Nhiều nhất cũng chỉ được một nửa.

Mà mặt số nào có hơn hai phiến đá thì số phần tử khả nghịch cũng là số chẵn. Chúng đi thành cặp, $a$ với $n-a$: trên mặt số năm phiến, 1 đi với 4 và 2 đi với 3. Vậy mặt số nào tách được thành hai phần không có ước chung ngoài 1, phần nào cũng lớn hơn 2, thì hết hy vọng.

Riêng phần 2 là ngoại lệ. Trên mặt số hai phiến đá chỉ có một phần tử khả nghịch để đặt chân, nên chân ấy lúc nào cũng ở nhà. Nó chẳng làm phiền gì chân kia. Vì thế chìa mới xoay ở 6, 10, 14 và 18.

Còn lại những gì? Còn những mặt số không tách được thành hai phần như thế. Đó là lũy thừa của một số nguyên tố, và hai lần lũy thừa của một số nguyên tố lẻ.

## Hai ngọn tháp

Ta hãy xây tháp. Ngọn thứ nhất có các tầng là mặt số 3, 9, 27, ..., ngọn thứ hai là 2, 4, 8, 16, ... Dưới chân mỗi ngọn đều là một số nguyên tố. Ở ngọn thứ nhất, tầng nào chìa cũng xoay. Ở ngọn thứ hai, chìa chỉ xoay ở hai tầng thấp nhất. Số 2 thua số 3 ở chỗ nào?

Hãy theo vũ công số 2 leo ngọn tháp thứ nhất. Trên mặt số ba phiến, anh về nhà sau hai nhịp, vì $2^2=4=1+3$. Trên mặt số chín phiến, 4 chưa phải là nhà. Vậy ở đó bao giờ anh mới về? Cứ hai nhịp, anh lại đứng ở một số có dạng $1+3u$, nên phải hỏi: số nhịp tăng gấp ba, tức là lập phương số ấy lên, thì được gì?

$$(1+3u)^3=1+9u+27u^2+27u^3$$

Tất cả nằm trong dòng này. Có số 1, rồi $9u$, còn mọi số hạng phía sau đều có thừa số 27. Nếu $u$ không chia hết cho 3 thì lập phương ấy bằng 1 cộng một bội của 9, nhưng không phải 1 cộng một bội của 27. Vậy mỗi lần lập phương, vũ công lên đúng một tầng, không bao giờ lên được hai.

| Nhịp | Vũ công số 2 đến được | Ở nhà trên 3 | Ở nhà trên 9 | Ở nhà trên 27 |
|---:|---|---|---|---|
| 2 | $4=1+3\cdot1$ | có | chưa | chưa |
| 6 | $64=1+9\cdot7$ | có | có | chưa |
| 18 | $262144=1+27\cdot9709$ | có | có | có |

Lên thêm một tầng thì tốn gấp ba số nhịp. Mà lên thêm một tầng, số phần tử khả nghịch cũng gấp ba: 2, 6, 18. Vũ công cần số nhịp đúng bằng số phần tử khả nghịch, ở tầng này và ở mọi tầng bên trên. Với lũy thừa của 5, của 7 hay của số nguyên tố lẻ $p$ nào khác, mọi việc cũng diễn ra như thế, chỉ thay lập phương bằng lũy thừa bậc $p$, vì ở đó các số hạng từ số hạng thứ ba trở đi cũng dư ra một thừa số $p$.

Giờ sang ngọn tháp thứ hai. Ở đây ta bình phương.

$$(1+2u)^2=1+4u+4u^2=1+4u(u+1)$$

Số hạng cuối $4u^2$ không dư thừa số nào. Nó nặng ngang với số hạng đứng trước, và cả hai gộp lại thành $4u(u+1)$. Trong hai số liền nhau $u$ và $u+1$ có một số chẵn. Cho nên bình phương của số lẻ nào cũng bằng 1 cộng một bội của **8**: $9=1+8$, $25=1+24$, $49=1+48$. Mới bình phương một lần, tất cả đã từ tầng 2 lên thẳng tầng 8, vượt qua luôn tầng 4. Mặt số tám phiến có bốn phần tử khả nghịch, nhưng sau hai nhịp thì tất cả đã ở nhà.

Từ đó trở đi, lên thêm một tầng thì phải bình phương thêm một lần, số nhịp gấp đôi mà số phần tử khả nghịch cũng gấp đôi. Nhưng một tầng đi trước ấy thì không bao giờ mất. Trên mặt số 16, tất cả ở nhà sau 4 nhịp, trong khi cần 8. Trên mặt số 32 là sau 8 nhịp, trong khi cần 16.

![Hình 4. Ở tháp của số 3, tầng nào cũng có đường đi dài nhất bằng số phần tử khả nghịch. Ở tháp của số 2, từ tầng 8 trở lên chỉ được một nửa.](figs/04-vi.svg)

## Ở mặt số mười sáu còn lại gì

Đừng tưởng chỗ nào chìa không xoay thì chỗ ấy lộn xộn. Trên mặt số mười sáu có tám phần tử khả nghịch: 1, 3, 5, 7, 9, 11, 13 và 15. Vũ công số 5 đi 1, 5, 9, 13 rồi về nhà. Bốn phiến còn lại chính là bốn phiến ấy nhìn từ bên kia phiến 0: $16-1=15$, $16-5=11$, $16-9=7$ và $16-13=3$.

![Hình 5. Các phần tử khả nghịch của mặt số mười sáu. Màu xanh là đường đi của vũ công số 5, màu cam là những phiến đối diện, ở phía bên kia phiến 0.](figs/05-vi.svg)

Vậy mỗi phần tử khả nghịch là một lũy thừa của 5, hoặc là số đối của một lũy thừa như thế. Từ tầng 8 trở lên, tầng nào cũng vậy. Ở đó một vũ công thì không đủ, nhưng một vũ công với một lần đổi bên thì đủ.

## Giỏi trên năm phiến, dở trên hai mươi lăm

Ngọn tháp thứ nhất vẫn còn một cái bẫy, và Oliver đã giẫm phải. Vũ công số 7 là căn nguyên thủy trên mặt số năm phiến, vì ở đó anh chính là vũ công số 2 và đi 1, 2, 4, 3. Oliver liền đặt mặt số hai mươi lăm phiến lên đĩa bên trái rồi cho gọi vũ công số 7. Mới bốn nhịp anh đã về nhà, vì $7^4=2401=96\cdot25+1$, trong khi cần đến hai mươi.

Thiếu điều gì? Ta đã nói rằng muốn lên tầng thứ hai thì tốn gấp ba số nhịp, với điều kiện lúc về nhà ở tầng thứ nhất, vũ công chưa ở nhà ở tầng thứ hai. Vũ công số 2 thỏa điều kiện ấy, vì 4 không phải là 1 trên mặt số chín phiến. Còn vũ công số 7 xui xẻo, về nhà trên 5 và trên 25 trong cùng một nhịp, và từ đó cứ đi trước một tầng mãi mãi.

Sửa cũng rẻ thôi. Thay anh bằng $7+5=12$. Trên mặt số năm phiến, 12 vẫn là vũ công ấy, nhưng $12^4=20736$ là phiến 11 trên mặt số hai mươi lăm. Vũ công số 12 là căn nguyên thủy ở đó, rồi trên 125, trên 625 và trên mọi tầng cao hơn. Chỉ cần ngó tầng thứ hai một lần là biết cho cả ngọn tháp: nếu $g$ hỏng ở đó thì $g+p$ không hỏng.

Còn với hai lần một mặt số như thế, ta chọn số lẻ. Vũ công số 2 ghé đủ mặt số 9, nhưng trên mặt số 18 thì bước của anh không gỡ lại được. Ở đó ta lấy $2+9=11$.

## Con đường đã đi

![Hình 6. Những mặt số nào bị từ chối, và những mặt số nào còn lại.](figs/06-vi.svg)

::: {.verse}
**Hai ngọn tháp**

| Tháp Ba bậc thẳng lên cao,
| Lập phương một lượt, bước vào tầng trên.
| Tầng nào cũng phải đi lên,
| Chẳng ai bỏ sót, chẳng quên bậc nào.
|
| Tháp Hai cũng bậc như nhau,
| Mà bình phương thử lần đầu xem đi:
| Vù qua tầng Bốn tức thì,
| Tầng Tám đã tới, súp thì bưng ra.
:::

Alice lau sạch bơ trên chìa rồi xoay thêm một lần nữa ở số 13, vì cô thích tiếng kêu của nó. Rồi cô nhìn sang chiếc đĩa bên phải. Dưới mỗi giờ bây giờ có một phiến đá: dưới giờ 1 là phiến 2, dưới giờ 5 là phiến 6, dưới giờ 9 là phiến 5. Đó là cả một bảng danh sách, chép lại được. Hai giờ thì cộng với nhau được. Khi ta cộng giờ, những phiến đá bên dưới sẽ ra sao?

## Bí mật toán học

> **Môđun nào có căn nguyên thủy.** Cho $n\ge2$. Tồn tại căn nguyên thủy modulo $n$ khi và chỉ khi $n$ là một trong các số
>
> $$2,\quad4,\quad p^k,\quad2p^k\qquad(p\text{ nguyên tố lẻ},\ k\ge1).$$
>
> **Hai phần.** Nếu $n=m_1m_2$, trong đó $m_1,m_2>2$ nguyên tố cùng nhau, thì mọi phần tử khả nghịch thỏa mãn $a^L\equiv1\pmod n$ với $L=\operatorname{lcm}(\varphi(m_1),\varphi(m_2))\le\varphi(n)/2$.
>
> **Hai ngọn tháp.** Cho $g$ là căn nguyên thủy modulo một số nguyên tố lẻ $p$. Nếu $g^{p-1}\not\equiv1\pmod{p^2}$ thì $g$ là căn nguyên thủy modulo mọi $p^k$. Nếu không thì $g+p$ có tính chất ấy. Modulo $2^k$ với $k\ge3$, mọi phần tử khả nghịch thỏa mãn $a^{2^{k-2}}\equiv1$, và các phần tử khả nghịch là các số $\pm5^j$ với $0\le j<2^{k-2}$.

Hai số nguyên tố cùng nhau không có ước chung nào ngoài 1, còn lcm là bội chung nhỏ nhất. Dấu $\pm$ nghĩa là lấy cả $5^j$ lẫn $-5^j$, và $-5^j$ là phiến $2^k-5^j$ sau khi bỏ các vòng trọn vẹn. Với lũy thừa của 2 từ 8 trở lên, cấp lớn nhất là $2^{k-2}$, trong khi $\varphi(2^k)=2^{k-1}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bốn loại mặt số | Ổ khóa có hai chiếc đĩa | Biết ngay có căn nguyên thủy hay không |
| Hai phần cùng lớn hơn 2 | Mỗi mặt số một bàn chân | Vì sao 12, 15 và 20 bị từ chối |
| Lập phương $1+3u$ | Bậc thang ngay thẳng, mỗi lần một tầng | Vì sao 9, 27, 81 có căn nguyên thủy |
| Bình phương $1+2u$ | Bậc đầu tiên nhảy vọt qua một tầng | Vì sao 8, 16, 32 không có |
| Ngó $p^2$ một lần | Vũ công số 7 trên hai mươi lăm phiến | Một số $g$ dùng cho cả ngọn tháp |

## Thử nghĩ xem

1. Với những mặt số nào trong các số 25, 28, 50, 54 và 100 thì chìa xoay?
2. Trên mặt số 35, vũ công đặt một chân ở 5 và một chân ở 7. Chậm nhất sau bao nhiêu nhịp thì cả hai chân ở nhà, và cần có bao nhiêu nhịp?
3. Viết phiến 7 trên mặt số mười sáu thành một lũy thừa của 5 hoặc số đối của một lũy thừa của 5.

::: {.answers}
**Lời giải.** 1. Chìa xoay với $25=5^2$, $50=2\cdot5^2$ và $54=2\cdot3^3$. Chìa không xoay với $28=4\cdot7$ và $100=4\cdot25$, vì cả hai phần đều lớn hơn 2. 2. Chậm nhất là cứ 4 nhịp và cứ 6 nhịp, nên sau 12 nhịp cả hai chân ở nhà. Có $4\cdot6=24$ phần tử khả nghịch, nên cần 24 nhịp. 3. $16-7=9$, và $9=25-16$ chính là $5^2$. Vậy 7 là $-5^2$.
:::

## Ghi chú lịch sử

**Tám tam giác thêm một.** Bình phương của một số lẻ bằng 1 cộng một bội của 8, điều này người Hy Lạp cổ đã đem ra bàn. Trong "Những câu hỏi về Platon", Plutarch nói bằng tam giác: lấy một số tam giác tám lần rồi thêm một thì được một số chính phương. Số tam giác là 1, 3, 6, 10, tức là số viên đá xếp thành hình tam giác với các hàng đầy đủ, và nó bằng một nửa của $u(u+1)$. Tám số như thế là $4u(u+1)$, thêm một viên nữa thì được $(2u+1)^2$. Giá có Plutarch ở đó, ông đã giải thích được cho Oliver vì sao bơ không giúp được gì.

*Nguồn: Plutarch, "Platonic Questions", câu hỏi V, trong "Essays and Miscellanies", Project Gutenberg, số 3052.*

**Những con số ngẫu nhiên về nhà quá sớm.** Máy tính cần những con số trông như do may rủi mà có. Một chương trình cũ tên là RANDU lấy mặt số $2^{31}$ phiến đá và cho vũ công số 65 539 chạy trên đó. Vũ công giẫm lên phiến nào thì phiến ấy được dùng thay cho súc sắc. Mặt số này có $2^{30}$ phần tử khả nghịch, nhưng ở tháp của số 2 thì không ai đi được quá $2^{29}$ bước, và sách hướng dẫn của Thư viện Khoa học GNU ghi đúng như thế: chu kỳ của RANDU chỉ là $2^{29}$. Sách còn cho biết RANDU đã thành ví dụ điển hình về một chương trình kém, vì cả những lý do khác nữa. Riêng chuyện đường đi ngắn thì không phải lỗi của vũ công. Lỗi ở ngọn tháp.

*Nguồn: GNU Scientific Library Reference Manual, chương "Random Number Generation", mục "Other random number generators".*
