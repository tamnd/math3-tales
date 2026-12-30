---
title: Những mặt số không ai quét hết được
form: 2
quote: "Chìa không kẹt đâu. Nó đã nghĩ kỹ rồi, và nó nói không."
by: "Giáo sư Abel, về chiếc chìa khóa bạc"
---

Oliver đã phết bơ lên chìa khóa mà nó vẫn không chịu xoay.

Ổ khóa treo trong sảnh trường dạy nhảy có hai chiếc đĩa tròn. Đĩa bên trái để đặt một mặt số của trường, nhưng chỉ giữ những phiến đá gỡ lại được, tức là các phần tử khả nghịch. Đĩa bên phải để đặt một chiếc đồng hồ có số giờ bằng số phiến đá ấy. Vũ công đứng ở phiến số 1 lúc 0 giờ, rồi mỗi giờ đi một bước. Nếu đồng hồ quay hết một vòng mà anh ghé đủ mọi phần tử khả nghịch thì chiếc chìa khóa bạc xoay được. Với cái sân 13 phiến đá, vũ công số 2 làm được: mười hai giờ, mười hai phiến.

Một vũ công như vậy gọi là **căn nguyên thủy** modulo $n$: cấp của người ấy, tức là số bước cho đến khi về phiến số 1, bằng $\varphi(n)$, số lượng tất cả các phần tử khả nghịch.

Lần này Oliver đặt lên đĩa mặt số tám phiến đá. Các phần tử khả nghịch là 1, 3, 5 và 7, nên đồng hồ có bốn giờ. Vũ công số 3 đi từ 1 sang 3, rồi $3\cdot3=9$ lại là 1. Mới hai giờ anh đã về đến nhà, trong khi đồng hồ mới quay được nửa vòng. Vũ công số 5 và số 7 cũng thế. Đến đoạn này thì Oliver đi lấy bơ.

![Hình 1. Ổ khóa với mặt số tám phiến đá. Bên trái, vũ công số 3 về nhà sau hai bước. Bên phải, hai trong bốn giờ bỏ trống.](figs/01-vi.svg)

## Mười chín mặt số, một chiếc chìa

Bà Lennadom không ưa cảnh bơ dính vào bạc. Bà bảo hai bạn thử lần lượt mọi mặt số từ 2 đến 20 để xem rốt cuộc chiếc chìa muốn gì.

![Hình 2. Các mặt số từ 2 đến 20. Dưới mỗi số là đường đi dài nhất của một vũ công và số phần tử khả nghịch. Hai số ấy bằng nhau thì chìa xoay.](figs/02-vi.svg)

Chìa từ chối năm lần: ở 8, 12, 15, 16 và 20.

Oliver đoán rằng chìa chỉ xoay với số nguyên tố. Đúng là số nguyên tố nào cũng xoay, nhưng 4, 6, 9, 10, 14 và 18 cũng xoay nốt. Cậu lại đoán rằng chìa ghét những số có nhiều ước. Nhưng 18 có sáu ước, ngang với số 12, còn số 8 thì chỉ có bốn. Điều quyết định là mặt số tách được thành những phần nào, và chìa có hai lý do khác nhau để từ chối.

::: {.verse}
**Chiếc chìa ở số Tám**

| Xoay xuôi rồi lại xoay ngang,
| Thổi phù một cái, chìa càng đứng im.
| Lấy thêm nửa lạng bơ mềm,
| Phết từ chuôi xuống, chìa thêm bóng ngời.
| "Bảy, rồi Chín, đã xoay rồi,
| Tới phiên số Tám sao ngồi lì ra?"
| Bơ tan từng giọt nhẩn nha,
| Nhỏ từ đĩa trái nhỏ qua đĩa bên.
:::

## Mỗi mặt số một bàn chân

Lý do thứ nhất hiện rõ ở số 15, tức là 3 nhân 5. Ở chương 1, ta đã biết rằng hai mặt số nhỏ không có ước chung nào ngoài 1 thì thay được cho một mặt số lớn: biết chỗ đứng trên mặt số 3 và chỗ đứng trên mặt số 5 là biết chỗ đứng trên mặt số 15. Vì thế, thay cho mười lăm phiến đá, vũ công có thể nhảy trên cả hai mặt số nhỏ cùng lúc, chân trái ở mặt số ba phiến, chân phải ở mặt số năm phiến. Anh về đến nhà khi cả hai chân đều ở nhà.

Dưới chân trái chỉ có hai phần tử khả nghịch là 1 và 2, nên chậm nhất cứ hai nhịp là chân ấy về nhà. Dưới chân phải có bốn phần tử khả nghịch, và chậm nhất cứ bốn nhịp là chân ấy về nhà. Vậy ở nhịp 4, cả hai chân đều ở nhà, dù trên lưng khâu số nào. Thế mà mười lăm phiến đá có $\varphi(15)=2\cdot4=8$ phần tử khả nghịch, nên căn nguyên thủy phải đi đủ tám bước.

![Hình 3. Vũ công số 2, một chân trên mặt số ba phiến, một chân trên mặt số năm phiến. Ở nhịp 4, cả hai chân cùng đứng trên phiến 1.](figs/03-vi.svg)

| Mặt số | Hai phần của nó | Cả hai chân ở nhà sau | Cần có |
|---:|---|---:|---:|
| 12 | 3 và 4: chân trái 2 nhịp, chân phải 2 nhịp | 2 | 4 |
| 15 | 3 và 5: chân trái 2 nhịp, chân phải 4 nhịp | 4 | 8 |
| 20 | 4 và 5: chân trái 2 nhịp, chân phải 4 nhịp | 4 | 8 |
| 18 | 2 và 9: chân trái nhịp nào cũng ở nhà, chân phải 6 nhịp | 6 | 6 |

Hai chân về sớm quá, bởi số phần tử khả nghịch của cả hai bên đều là số chẵn. Giả sử dưới chân này có $2r$ phần tử khả nghịch, dưới chân kia có $2s$. Đến nhịp $2rs$, chân này đã đi trọn $s$ vòng, chân kia đã đi trọn $r$ vòng, nên cả hai cùng ở nhà. Vậy mà có tới $2r\cdot2s=4rs$ phần tử khả nghịch, gấp đôi số nhịp ấy.

Mà mặt số nào có hơn hai phiến đá thì số phần tử khả nghịch cũng là số chẵn, vì chúng đi thành cặp, $a$ với $n-a$. Trên mặt số năm phiến, 1 đi với 4 và 2 đi với 3. Nếu $b$ gỡ được $a$ thì $n-b$ gỡ được $n-a$, vì hai dấu trừ nhân với nhau thì mất. Và không có $a$ nào tự ghép với chính nó: muốn thế thì $n$ phải bằng $2a$, mà phiến đá là ước của $n$ thì chỉ gỡ được khi nó là 1. Vậy mặt số nào tách được thành hai phần không có ước chung ngoài 1, phần nào cũng lớn hơn 2, thì hết hy vọng.

Riêng phần có hai phiến đá là ngoại lệ. Ở đó chỉ có một phần tử khả nghịch để đặt chân, nên chân ấy lúc nào cũng ở nhà. Vì thế chìa mới xoay ở 6, 10, 14 và 18.

Còn lại những gì? Còn những mặt số không tách được thành hai phần như thế. Đó là lũy thừa của một số nguyên tố, và hai lần lũy thừa của một số nguyên tố lẻ.

## Hai ngọn tháp

Ta hãy xây tháp. Ngọn thứ nhất có các tầng là mặt số 3, 9, 27, ..., ngọn thứ hai là 2, 4, 8, 16, ... Ở ngọn thứ nhất, tầng nào chìa cũng xoay. Ở ngọn thứ hai, chìa chỉ xoay ở hai tầng thấp nhất. Số 2 thua số 3 ở chỗ nào?

Hãy theo vũ công số 2 leo ngọn tháp thứ nhất. Trên mặt số ba phiến, anh về nhà ở nhịp 2, vì $2^2=4=1+3$. Trên mặt số chín phiến thì bao giờ anh mới về? Chín phiến đá là ba vòng của ba phiến, nên ai ở nhà trên 9 thì cũng ở nhà trên 3. Vậy cấp của anh trên mặt số 9 phải là bội của 2. Cấp ấy lại là ước của 6, số phần tử khả nghịch. Thế thì nó là 2 hoặc 6. Ở nhịp 2 anh đang đứng trên phiến 4, chưa phải nhà. Vậy nó là 6.

Từ nhịp 2 đến nhịp 6, số nhịp tăng gấp ba, tức là lấy $2^2$ nhân với chính nó ba lần: ta lập phương số ấy lên. Thử vài số xem: $4=1+3$ thành $64=1+9\cdot7$, còn $7=1+3\cdot2$ thành $343=1+9\cdot38$. Số đang ở nhà trên 3 đã thành số ở nhà trên 9. Liệu lập phương một lần có đưa được anh lên thẳng 27 không? Muốn trả lời cho mọi số có dạng $1+3u$ thì phải dùng chữ.

$$(1+3u)^3=1+9u+27u^2+27u^3$$

Hai số hạng cuối đều là bội của 27. Vậy mọi chuyện tùy ở $9u$, mà số này chỉ là bội của 27 khi $u$ chia hết cho 3. Với 4 và 7 thì $u$ là 1 và 2, đều không chia hết. Vậy mỗi lần lập phương, vũ công lên đúng một tầng, không bao giờ lên được hai. Lần lập phương sau bắt đầu từ $1+9u$, và mọi việc lặp lại ở cao hơn một tầng.

| Nhịp | Vũ công số 2 đến được | Ở nhà trên 3 | Ở nhà trên 9 | Ở nhà trên 27 |
|---:|---|---|---|---|
| 2 | $4=1+3\cdot1$ | có | chưa | chưa |
| 6 | $64=1+9\cdot7$ | có | có | chưa |
| 18 | $262144=1+27\cdot9709$ | có | có | có |

Lên thêm một tầng thì số nhịp gấp ba. Mà lên thêm một tầng, số phần tử khả nghịch cũng gấp ba: 2, 6, 18. Vậy ở tầng nào vũ công số 2 cũng là căn nguyên thủy.

Với lũy thừa của 5, của 7 hay của số nguyên tố lẻ $p$ nào khác, mọi việc cũng diễn ra như thế, chỉ thay lập phương bằng lũy thừa bậc $p$. Với số 5 thì $(1+5u)^5=1+25u+250u^2$ rồi cứ thế tiếp. Số hạng $25u$ đưa anh lên một tầng, còn từ 250 trở đi, tất cả đều là bội của 125 nên không gây rắc rối gì.

Ở ngọn tháp thứ hai, ta bình phương. Lần này số hạng cuối lại gây rắc rối.

$$(1+2u)^2=1+4u+4u^2=1+4u(u+1)$$

Số hạng $4u^2$ quan trọng không kém số hạng $4u$ đứng trước, và cả hai gộp lại thành $4u(u+1)$. Trong hai số liền nhau $u$ và $u+1$ có một số chẵn. Cho nên bình phương của số lẻ nào cũng bằng 1 cộng một bội của **8**: $9=1+8$, $25=1+24$, $49=1+48$. Mới bình phương một lần, tất cả đã từ tầng 2 vượt qua tầng 4 mà lên thẳng tầng 8. Mặt số tám phiến có bốn phần tử khả nghịch, nhưng đến nhịp 2 thì vũ công nào cũng đã ở nhà.

Từ đó trở đi, lên thêm một tầng thì nhiều nhất phải bình phương thêm một lần, số nhịp gấp đôi mà số phần tử khả nghịch cũng gấp đôi. Đã vượt trước một tầng thì cứ vượt trước mãi. Trên mặt số 16, tất cả ở nhà ở nhịp 4, trong khi cần 8. Trên mặt số 32 là nhịp 8, trong khi cần 16.

![Hình 4. Ở tháp của số 3, tầng nào cũng có đường đi dài nhất bằng số phần tử khả nghịch. Ở tháp của số 2, từ tầng 8 trở lên chỉ được một nửa.](figs/04-vi.svg)

## Ở mặt số mười sáu còn lại gì

Ở chỗ chìa không xoay vẫn có trật tự. Trên mặt số mười sáu có tám phần tử khả nghịch: 1, 3, 5, 7, 9, 11, 13 và 15. Vũ công số 5 đi 1, 5, 9, 13 rồi về nhà. Bốn phiến còn lại chính là bốn phiến ấy nhìn từ bên kia phiến 0: $16-1=15$, $16-5=11$, $16-9=7$ và $16-13=3$.

![Hình 5. Các phần tử khả nghịch của mặt số mười sáu. Màu xanh là đường đi của vũ công số 5. Đường đứt nét qua phiến 0 là tấm gương, và màu cam là hình trong gương.](figs/05-vi.svg)

Vậy mỗi phần tử khả nghịch là một lũy thừa của 5, hoặc là số đối của một lũy thừa như thế. Từ tầng 8 trở lên, tầng nào cũng vậy. Ở đó một vũ công thì không đủ, phải thêm một tấm gương.

## Giỏi trên năm phiến, dở trên hai mươi lăm

Oliver lại đặt mặt số hai mươi lăm phiến lên đĩa bên trái rồi cho gọi vũ công số 7. Trên mặt số năm phiến, người ấy là căn nguyên thủy, vì ở đó 7 chính là 2, và anh đi 1, 2, 4, 3. Nhưng trên hai mươi lăm phiến, mới đến nhịp 4 anh đã về nhà, vì $7^4=2401=96\cdot25+1$, trong khi cần đến hai mươi.

Vũ công số 2 về nhà trên 3 ở nhịp 2, và lúc ấy anh chưa ở nhà trên 9. Còn vũ công số 7 về nhà trên 5 và trên 25 trong cùng một nhịp, nên ở mọi tầng cao hơn anh cứ về sớm hơn một tầng như thế.

Sửa cũng dễ thôi. Ta lấy $7+5=12$. Trên mặt số năm phiến, 12 vẫn là vũ công ấy, nhưng $12^4=20736$ là phiến 11 trên mặt số hai mươi lăm, không phải phiến 1. Vậy ở đó anh cần đủ hai mươi nhịp, rồi anh là căn nguyên thủy trên 125, trên 625 và trên mọi tầng cao hơn. Vũ công $g$ mà hỏng ở tầng thứ hai thì $g+p$ không hỏng.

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
| Tháp Hai nom chẳng khác đâu,
| Mà bình phương thử lượt đầu xem đi:
| Vù qua tầng Bốn tức thì,
| Lên luôn tầng Tám, vừa khi súp về.
:::

Alice lau sạch bơ trên chìa rồi xoay thêm một lần nữa ở số 13, vì cô thích tiếng kêu của nó. Rồi cô nhìn sang chiếc đĩa bên phải. Dưới mỗi giờ bây giờ có một phiến đá: dưới giờ 1 là phiến 2, dưới giờ 5 là phiến 6, dưới giờ 9 là phiến 5. Đó là cả một danh sách. Hai giờ thì cộng với nhau được. Khi ta cộng giờ, những phiến đá bên dưới sẽ ra sao?

## Bí mật toán học

> **Môđun nào có căn nguyên thủy.** Cho $n\ge2$. Tồn tại căn nguyên thủy modulo $n$ khi và chỉ khi $n$ là một trong các số
>
> $$2,\quad4,\quad p^k,\quad2p^k\qquad(p\text{ nguyên tố lẻ},\ k\ge1).$$
>
> **Hai phần.** Nếu $n=m_1m_2$, trong đó $m_1,m_2>2$ nguyên tố cùng nhau, thì mọi phần tử khả nghịch thỏa mãn $a^L\equiv1\pmod n$ với $L=\operatorname{lcm}(\varphi(m_1),\varphi(m_2))\le\varphi(n)/2$.
>
> **Hai ngọn tháp.** Cho $g$ là căn nguyên thủy modulo một số nguyên tố lẻ $p$. (Ở đây $p^2$ là tầng thứ hai.) Nếu $g^{p-1}\not\equiv1\pmod{p^2}$ thì $g$ là căn nguyên thủy modulo mọi $p^k$. Nếu không thì $g+p$ có tính chất ấy. Modulo $2^k$ với $k\ge3$, mọi phần tử khả nghịch thỏa mãn $a^{2^{k-2}}\equiv1$, và các phần tử khả nghịch là các số $\pm5^j$ với $0\le j<2^{k-2}$.

Hai số nguyên tố cùng nhau không có ước chung nào ngoài 1, còn lcm là bội chung nhỏ nhất. Vì sao $g$ hỏng mà $g+p$ lại được? Modulo $p^2$ thì $(g+p)^{p-1}\equiv g^{p-1}+(p-1)g^{p-2}p$, và số hạng thêm vào không phải là bội của $p^2$. Dấu $\pm$ nghĩa là lấy cả $5^j$ lẫn $-5^j$, và $-5^j$ là phiến $2^k-5^j$ sau khi bỏ các vòng trọn vẹn. Với lũy thừa của 2 từ 8 trở lên, cấp lớn nhất là $2^{k-2}$, trong khi $\varphi(2^k)=2^{k-1}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bốn loại mặt số | Ổ khóa có hai chiếc đĩa | Biết ngay có căn nguyên thủy hay không |
| Hai phần cùng lớn hơn 2 | Mỗi mặt số một bàn chân | Vì sao 12, 15 và 20 bị từ chối |
| Lập phương $1+3u$ | Bậc thang đều nhau, mỗi lần một tầng | Vì sao 9, 27, 81 có căn nguyên thủy |
| Bình phương $1+2u$ | Bước đầu tiên vượt qua một tầng | Vì sao 8, 16, 32 không có |
| Ngó $p^2$ một lần | Vũ công số 7 trên hai mươi lăm phiến | Một số $g$ dùng cho cả ngọn tháp |

## Thử nghĩ xem

1. Với những mặt số nào trong các số 25, 28, 50, 54 và 100 thì chìa xoay?
2. Trên mặt số 35, vũ công đặt một chân ở 5 và một chân ở 7. Chậm nhất sau bao nhiêu nhịp thì cả hai chân ở nhà, và cần có bao nhiêu nhịp?
3. Viết phiến 7 trên mặt số mười sáu thành một lũy thừa của 5 hoặc số đối của một lũy thừa của 5.

::: {.answers}
**Lời giải.** 1. Chìa xoay với $25=5^2$, $50=2\cdot5^2$ và $54=2\cdot3^3$. Chìa không xoay với $28=4\cdot7$ và $100=4\cdot25$, vì cả hai phần đều lớn hơn 2. 2. Chậm nhất là cứ 4 nhịp và cứ 6 nhịp, nên sau 12 nhịp cả hai chân ở nhà. Có $4\cdot6=24$ phần tử khả nghịch, nên cần 24 nhịp. 3. $16-7=9$, và $9=25-16$ chính là $5^2$. Vậy 7 là $-5^2$.
:::

## Ghi chú lịch sử

**Tám tam giác thêm một.** Bình phương của một số lẻ bằng 1 cộng một bội của 8, điều này người Hy Lạp cổ đã biết. Trong "Những câu hỏi về Platon", Plutarch nói bằng tam giác: lấy một số tam giác tám lần rồi thêm một thì được một số chính phương. Số tam giác là 1, 3, 6, 10, tức là số viên đá xếp thành hình tam giác với các hàng đầy đủ, và nó bằng một nửa của $u(u+1)$. Tám số như thế là $4u(u+1)$, thêm một viên nữa thì được $(2u+1)^2$.

*Nguồn: Plutarch, "Platonic Questions", câu hỏi V, trong "Essays and Miscellanies", Project Gutenberg, số 3052.*

**Những con số ngẫu nhiên về nhà quá sớm.** Máy tính cần những con số trông như do may rủi mà có. Một chương trình cũ tên là RANDU lấy mặt số $2^{31}$ phiến đá và cho vũ công số 65 539 chạy trên đó. Vũ công giẫm lên phiến nào thì phiến ấy được dùng thay cho xúc xắc. Mặt số này có $2^{30}$ phần tử khả nghịch, nhưng ở tháp của số 2 thì không ai đi được quá $2^{29}$ bước, và sách hướng dẫn của Thư viện Khoa học GNU ghi đúng như thế: chu kỳ của RANDU chỉ là $2^{29}$. Sách còn cho biết RANDU đã thành ví dụ điển hình về một chương trình kém, vì cả những lý do khác nữa. Trên mặt số này, đổi vũ công khác cũng không đi được lâu hơn.

*Nguồn: GNU Scientific Library Reference Manual, chương "Random Number Generation", mục "Other random number generators".*
