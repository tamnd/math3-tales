---
title: Khi nào vũ công về đến nhà?
form: 2
quote: "Ai chưa đứng trên phiến đá số 1 thì được ngửi mùi súp, nhưng chưa được ăn."
by: "Nội quy trường dạy nhảy, điều 4, cũng là điều cuối"
---

Ở trường dạy nhảy của bà Lennadom, muốn ăn súp thì phải đứng trên phiến đá số 1. Bà Lennadom là chủ trường, dáng cao và thẳng đến nỗi học trò mới thỉnh thoảng treo nhầm mũ lên người bà. Theo bà, một vũ công đang đói thì không bao giờ quên đường về nhà.

Sân trường là một mặt số có mười ba phiến đá, đánh số từ 0 đến 12. Ai cũng bắt đầu từ phiến đá số 1. Trên lưng mỗi vũ công khâu một con số, và con số ấy không bao giờ đổi. Cứ mỗi nhịp trống, vũ công lấy số của phiến đá dưới chân nhân với số trên lưng mình, rồi bước sang phiến đá mang số vừa tìm được. Kết quả lớn quá thì bỏ đi những vòng mười ba trọn vẹn.

Vũ công số 5 nhảy thử cho Alice và Oliver xem. Nhịp thứ nhất: $1\cdot5=5$, sang phiến 5. Nhịp thứ hai: $5\cdot5=25$, mà $25-13=12$, sang phiến 12. Nhịp thứ ba: $12\cdot5=60$, mà $60-52=8$, sang phiến 8. Nhịp thứ tư: $8\cdot5=40$, mà $40-39=1$. Thế là về đến nhà. Anh cúi chào rồi nhận bát súp.

![Hình 1. Đường đi của vũ công số 5. Sau bốn nhịp, anh trở lại phiến đá số 1. Con mèo Euclid ngủ trên phiến 0, nơi không vũ công nào đặt chân tới.](figs/01-vi.svg)

Sau $k$ nhịp, số 1 đã được nhân $k$ lần với con số $a$ trên lưng. Tích ấy viết là $a^k$, và vũ công số $a$ đang đứng trên phiến $a^k$, sau khi bỏ hết các vòng trọn vẹn. Số nhịp cần để về nhà lần đầu tiên gọi là **cấp** của $a$ modulo 13. Hai chữ "modulo 13" chỉ có nghĩa là ta bỏ đi các vòng mười ba. Cấp được viết là

$$\operatorname{ord}_{13}(5)=4.$$

Nghe chữ "cấp", ta dễ nghĩ đến cấp trên với cấp dưới. Ở đây cấp là một khoảng thời gian: bao nhiêu nhịp nữa thì có bát súp đầu tiên?

## Bà bếp xin một danh sách

Bà bếp của trường không mê nhảy múa, nhưng phải biết lúc nào bưng bát của ai ra. Alice, cô bé có mẩu phấn trong túi, bèn đi theo cả mười hai vũ công và ghi lại.

| Vũ công | Đường đi | Số bước đến khi về nhà |
|---|---|---:|
| 1 | 1 | 1 |
| 12 | 1, 12 | 2 |
| 3 và 9 | vũ công số 3: 1, 3, 9 | 3 |
| 5 và 8 | vũ công số 5: 1, 5, 12, 8 | 4 |
| 4 và 10 | vũ công số 4: 1, 4, 3, 12, 9, 10 | 6 |
| 2, 6, 7 và 11 | vũ công số 2: 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7 | 12 |

Oliver cứ tưởng số to thì phải về thật nhanh, hoặc ít ra cũng thật chậm. Vậy mà số 12 chỉ cần hai bước, còn số 11 lại cần tới mười hai bước. Nhìn con số trên lưng, cậu không đoán được gì về thời gian.

Cột cuối còn một chỗ lạ nữa. Trong cột có 1, 2, 3, 4, 6 và 12. Không ai cần năm bước, cũng không ai cần bảy, tám, chín, mười hay mười một bước. Bà bếp đã bày sẵn mười hai chiếc thìa cho các số bước từ 1 đến 12, và một nửa số thìa còn nguyên chưa ai đụng đến.

![Hình 2. Mỗi ô vuông là một bước trên đường về nhà. Ở các nhịp 5, 7, 8, 9, 10 và 11, không có ai về nhà lần đầu.](figs/02-vi.svg)

Vì sao không ai cần năm bước? Trước khi trả lời, còn một câu hỏi gấp hơn, câu hỏi đã làm Alice mất ngủ.

## Con đường dẫn vào một cái vòng

Cả sân chỉ có mười ba phiến đá, nên ai nhảy mãi thì cũng có lúc bước trúng một phiến mình đã qua. Từ đó trở đi mọi thứ lặp lại. Nhưng ai dám chắc phiến ấy là phiến số 1? Alice vẽ ra điều cô đang lo: một con đường rời khỏi nhà, rồi đến một cái vòng, và anh vũ công tội nghiệp cứ quay trong đó cho đến khi súp nguội. Đoạn đường nằm trước cái vòng, ta gọi là cái **đuôi**.

![Hình 3. Bên trái là điều Alice lo sợ. Bên phải là đầu mút của cái đuôi khi nhìn gần: hai mũi tên cùng đi vào một phiến đá.](figs/03-vi.svg)

Hãy nhìn chỗ cái đuôi nối vào cái vòng. Có hai mũi tên cùng đến đó, một từ cái đuôi, một từ cái vòng. Nghĩa là hai phiến đá khác nhau, nhân với cùng một số, lại ra cùng một phiến đá. Chuyện đó có xảy ra được không?

Với vũ công số 5 thì không, vì bước của anh gỡ lại được. Ta có $5\cdot8=40$, mà 40 bỏ ba vòng thì còn 1, cho nên đã lỡ nhân với 5 thì chỉ cần nhân với 8 là lùi về chỗ cũ. Đứng trên một phiến đá mà muốn biết mình vừa từ đâu tới, anh nhân với 8 và được đúng một phiến, không phải hai.

Bây giờ hãy đi theo anh cho đến khi, lần đầu tiên, có một phiến đá bị giẫm lại. Giả sử lần trước anh đã từ một phiến khác bước sang phiến này. Lần này anh lại bước tới nó. Cả hai lần anh đều đến từ cùng một phiến, vì nhân với 8 chỉ cho một kết quả. Nhưng như thế thì phiến kia cũng đã bị giẫm hai lần, mà lại còn sớm hơn. Không thể được, vì ta đang xét phiến bị giẫm lại đầu tiên. Vậy lần trước anh không từ đâu bước tới cả, anh xuất phát ở đó. Phiến ấy là phiến số 1, đường đi không có đuôi, và vũ công số 5 đã về nhà.

Những số gỡ lại được như vậy gọi là **phần tử khả nghịch**, và số dùng để gỡ là nghịch đảo của nó. Ở chương 1, ta đã biết cách nhận ra chúng: $a$ khả nghịch modulo $n$ khi $a$ và $n$ không có ước chung nào ngoài 1, và chỉ khi đó. Mười ba là số nguyên tố, nên các phiến từ 1 đến 12 đều khả nghịch.

Còn người không gỡ lại được thì sao? Sân sau có một mặt số chỉ gồm mười hai phiến đá. Ở đó vũ công số 2 đi 1, 2, 4, 8. Tiếp theo là $16-12=4$. Từ đó về sau anh cứ đi từ 4 sang 8 rồi từ 8 về 4. Hai số 2 và 12 có ước chung là 2, nên kể từ bước đầu tiên, phiến nào anh giẫm lên cũng mang số chẵn, mà 1 lại là số lẻ.

![Hình 4. Vũ công số 2 trên mặt số mười hai phiến đá. Hai mũi tên cùng đi vào phiến 4, và không mũi tên nào dẫn về phiến 1.](figs/04-vi.svg)

Vậy phần tử khả nghịch nào cũng có cấp, và chỉ phần tử khả nghịch mới có cấp. Vì nếu ai đó về được đến nhà, chẳng hạn $a^k$ là 1, thì bước của người ấy gỡ lại được: $a$ nhân với $a^{k-1}$ là 1.

::: {.verse}
**Bát súp ở phiến số 1**

| Trống khua một tiếng, súp vừa sôi,
| Số Năm nhẹ bước bốn lần thôi.
| Về đến phiến Một, anh cúi chào,
| Thìa kêu lách cách, súp ngọt ngào.
|
| Số Hai lạc bước ở sân sau,
| Bốn, Tám rồi Bốn, nối theo nhau.
| Bà bếp múc súp, ngó ra đường:
| Một bát còn nguyên, nguội giữa sương.
:::

## Một nghìn nhịp trống

Ngày lễ thì trống không nghỉ. Ai về đến nhà rồi vẫn nhảy tiếp, và vòng cũ lại bắt đầu. Hỏi sau 1000 nhịp, vũ công số 5 đứng ở đâu?

Không cần ai phải nhảy để trả lời. Vũ công số 5 về nhà ở các nhịp 4, 8, 12, ... Anh có riêng một chiếc đồng hồ nhỏ với bốn giờ: đá thì đếm theo vòng mười ba, còn nhịp của anh đếm theo vòng bốn. Ta có $1000=250\cdot4$, nên lúc ấy anh đang ở nhà. Vũ công số 3 cứ ba nhịp lại về nhà, mà $1000=333\cdot3+1$. Sau 333 vòng anh đi thêm một bước nữa, nên đang đứng trên phiến 3.

![Hình 5. Vũ công số 5 cần hai mặt số. Trên đá, ta bỏ các vòng mười ba. Trên đồng hồ đếm bước, ta bỏ các vòng bốn.](figs/05-vi.svg)

Ai cũng có lúc nhầm hai chiếc đồng hồ này với nhau. Trên sân đá, 13 cũng là 0. Trên số mũ thì không. Sau 0 nhịp, vũ công số 5 vẫn còn đứng trên phiến 1, nên $5^0$ là 1. Còn $5^{13}$ là phiến 5, vì $13=3\cdot4+1$.

Chiếc đồng hồ đếm bước cho ta một quy tắc dùng được ở mọi nhịp $m$. Đem $m$ chia cho cấp $d$, ta được $m=qd+r$, với số dư $r$ nhỏ hơn $d$. Đi trọn $q$ vòng thì chẳng có gì thay đổi, nên vũ công đứng trên phiến $a^r$. Nếu $r$ bằng 0, người ấy ở nhà. Nếu $r$ khác 0, người ấy đang vắng nhà, vì $d$ là lần về sớm nhất mà $r$ còn nhỏ hơn $d$. Tóm lại, vũ công ở nhà đúng vào các nhịp là bội của cấp.

## Vì sao không ai cần năm bước

Giờ trở lại với mấy chiếc thìa của bà bếp. Vòng của vũ công số 5 có bốn phiến: 1, 5, 12, 8. Vậy tám phiến còn lại cả ngày làm gì?

Hãy cho anh xuất phát từ phiến 2, chỉ một lần này thôi. Anh sang phiến $10$, rồi $50-39=11$, rồi $55-52=3$, rồi $15-13=2$. Lại đúng bốn phiến. Phiến 4 vẫn chưa ai qua. Từ đó anh sang 7, sang 9, sang 6 rồi về 4.

![Hình 6. Phép nhân với 5 chia mười hai phiến đá thành ba vòng, mỗi vòng bốn phiến. Không thừa phiến nào.](figs/06-vi.svg)

Ba vòng, mỗi vòng bốn phiến, gộp lại vừa khít mười hai phiến đá. Đây không phải chuyện may rủi.

| Câu hỏi | Với vũ công số 5 | Vì sao đúng với mọi phần tử khả nghịch |
|---|---|---|
| Hai vòng có thể chung một phiến đá không? | Không | Bước nào cũng gỡ lại được, nên không phiến nào có hai mũi tên đi vào |
| Có vòng nào ngắn hơn vòng khác không? | Không, vòng nào cũng 4 phiến | Xuất phát từ phiến $s$ thì sau $k$ nhịp đứng ở $s\cdot5^k$. Muốn đó là $s$ thì $5^k$ phải là 1, vì $s$ cũng gỡ lại được |
| Có phiến nào bị bỏ sót không? | Không | Cứ cho anh xuất phát từ phiến bị sót, phiến ấy sẽ có vòng của nó |

Vậy mười hai phiến đá được chia thành những vòng dài bằng nhau, và độ dài ấy chính là cấp. Vòng 1, 2, 3, 4, 6 hay 12 phiến đều xếp vừa mười hai. Vòng 5 phiến thì không: hai phiến cuối cùng chẳng biết đi vòng nào. Vì thế không ai cần năm bước, và chiếc thìa thứ năm vẫn sạch nguyên.

Lập luận trên không cần đến số 13. Cứ lấy một mặt số có $n$ phiến đá rồi đếm các phần tử khả nghịch. Số lượng ấy viết là $\varphi(n)$, với một chữ cái Hy Lạp đọc là "phi". Mỗi phần tử khả nghịch chia $\varphi(n)$ phiến đá này thành những vòng dài bằng nhau, cho nên **cấp của mỗi phần tử khả nghịch là một ước của $\varphi(n)$**. Đến nhịp thứ $\varphi(n)$ thì tất cả cùng ở nhà.

Điều ngược lại thì chưa chắc đúng. Sân sau với mười hai phiến đá có các phần tử khả nghịch 1, 5, 7 và 11. Có bốn phần tử, nên cấp 4 không bị cấm. Thế nhưng $5^2=25$, $7^2=49$ và $11^2=121$ ở đó đều là 1, nên chẳng ai cần quá hai bước. Ước nào thật sự xuất hiện lại là một câu hỏi khác.

## Mỗi nhịp đi mấy bước liền

Còn một câu hỏi nữa, mà truyện nào về sau cũng gần như phải dùng đến câu trả lời. Nếu trong mỗi nhịp, vũ công đi liền mấy bước thì sao?

Vũ công số 2 cần mười hai bước. Nếu mỗi nhịp anh đi ba bước thì sau bốn nhịp đã về nhà, vì $4\cdot3=12$. Nếu mỗi nhịp anh đi năm bước thì trên đồng hồ đếm bước, anh lần lượt gặp các giờ 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7 và 0. Không sót giờ nào.

Vì sao không sót giờ nào? Sau $m$ nhịp, anh đã đi $5m$ bước, và anh chỉ ở nhà khi $5m$ chia hết cho 12. Mà $12=2\cdot2\cdot3$, còn trong số 5 không có thừa số 2, cũng không có thừa số 3. Vậy $m$ phải tự mang đủ các thừa số ấy, và anh cần mười hai nhịp. Trước lúc về nhà không giờ nào lặp lại, vì đường đi không có đuôi. Mười hai nhịp, mười hai giờ khác nhau: thế là đủ cả mặt đồng hồ. Đi ba bước một thì khác. Số 3 đã góp sẵn thừa số 3, nên $m$ chỉ cần mang $2\cdot2=4$.

Ta gọi đây là **quy tắc bước nhảy**. Nếu số bước mỗi nhịp và số giờ không có ước chung nào ngoài 1 thì vũ công gặp đủ mọi giờ. Nếu có, anh về nhà sớm hơn: cấp phải chia cho ước chung lớn nhất. Đi ba bước một trên mười hai giờ thì cần $12:3=4$ nhịp.

## Con đường đã đi

![Hình 7. Từ cái cúi chào đầu tiên đến ngăn thìa còn sạch.](figs/07-vi.svg)

::: {.verse}
**Những vòng bằng nhau**

| Bước đi gỡ lại được rồi
| Vòng quanh mấy cũng về nơi bắt đầu.
| Đếm từng nhịp một, hồi lâu,
| Ấy là cấp đó, ghi sâu trong lòng.
| Bao nhiêu vòng trọn, bỏ xong,
| Chỉ còn phần lẻ bước trong sân này.
| Chia thành vòng nhỏ đều tay,
| Mười hai phiến đá xếp đầy, chẳng dư.
:::

Tối đến, bà bếp ngồi đếm bát. Một người cần một bước, một người cần hai bước. Rồi hai người cần ba, hai người cần bốn, hai người cần sáu, và bốn người cần mười hai. Bà bảo chắc phải có ai sắp đặt chuyện này. Alice nhìn dãy 1, 1, 2, 2, 2, 4 trên tấm bảng nhà bếp. Nếu không ai sắp đặt, thì những con số ấy từ đâu ra?

## Bí mật toán học

> **Cấp.** Cho $a$ và $n$ nguyên tố cùng nhau. Cấp $\operatorname{ord}_n(a)$ là số $k\ge1$ nhỏ nhất sao cho $a^k\equiv1\pmod n$. Số ấy tồn tại vì $a$ có nghịch đảo modulo $n$.
>
> **Đồng hồ đếm bước.** Nếu $d=\operatorname{ord}_n(a)$ thì
>
> $$\begin{gathered}a^m\equiv1\pmod n\iff d\mid m,\\a^i\equiv a^j\pmod n\iff i\equiv j\pmod d.\end{gathered}$$
>
> **Các vòng bằng nhau.** Cấp của $a$ là ước của $\varphi(n)$, số phần tử khả nghịch modulo $n$. Do đó $a^{\varphi(n)}\equiv1\pmod n$ với mọi phần tử khả nghịch $a$.
>
> **Quy tắc bước nhảy.** $\operatorname{ord}_n(a^k)=d/\gcd(k,d)$, trong đó vẫn đặt $d=\operatorname{ord}_n(a)$. Vậy nếu $\gcd(k,d)=1$ thì $a^k$ có cùng cấp với $a$.

Hai số nguyên tố cùng nhau là hai số không có ước chung nào ngoài 1. Ký hiệu $a\equiv b\pmod n$ đọc là "$a$ đồng dư với $b$ modulo $n$": trên mặt số $n$ phiến đá, $a$ và $b$ là cùng một phiến. Gạch đứng trong $d\mid m$ nghĩa là $d$ là ước của $m$. Mũi tên hai đầu đọc là "khi và chỉ khi". Còn gcd là ước chung lớn nhất.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cấp | Bát súp đầu tiên | Cho biết khi nào lũy thừa trở lại 1 |
| Phần tử khả nghịch | Một bước gỡ lại được | Không có nó thì không về được nhà |
| Đồng hồ đếm bước | Mặt số thứ hai, có $d$ giờ, dành cho nhịp | Tính $5^{1000}$ trong một dòng |
| Các vòng | Mười hai phiến đá, ba vòng bốn phiến | Cấp chỉ có thể là ước của $\varphi(n)$ |
| Quy tắc bước nhảy | Đi năm giờ một thì gặp đủ mười hai giờ | Từ một cấp đã biết suy ra nhiều cấp khác |

## Thử nghĩ xem

1. Trên mặt số có 7 phiến đá, vũ công số 2 cần mấy bước? Sau 100 nhịp người ấy ở đâu?
2. Mặt số 11 phiến đá có mười phần tử khả nghịch, từ 1 đến 10. Ở đó có thể có những cấp nào? Vũ công số 3 có cấp nào trong số ấy?
3. Trên mặt số 15 phiến đá, vũ công số 3 xuất phát từ phiến 1. Chuyện gì xảy ra, và phần nào trong lập luận không còn đúng?

::: {.answers}
**Lời giải.** 1. Đường đi là 1, 2, 4 rồi $8-7=1$, nên cần ba bước. $100=33\cdot3+1$, nên người ấy đứng trên phiến 2. 2. Chỉ có thể là các ước của 10, tức là 1, 2, 5 và 10. Vũ công số 3 đi 1, 3, 9, 5, 4 rồi $12-11=1$, nên cấp là 5. 3. Người ấy đi 1, 3, 9, 12, 6 rồi $18-15=3$, và cứ quay trong một vòng không có phiến 1. Vì 3 và 15 có ước chung là 3, phép nhân với 3 không gỡ lại được, và phiến 3 có hai mũi tên đi vào: một từ phiến 1, một từ phiến 6.
:::

## Ghi chú lịch sử

**Chứng minh dài quá.** Ngày 18 tháng 10 năm 1640, Pierre de Fermat viết cho Bernard Frenicle de Bessy một lá thư nói về lũy thừa của một số. Theo ông, số nguyên tố nào cũng là ước của một lũy thừa nào đó trừ đi 1, và số mũ của lũy thừa ấy là ước của số nguyên tố trừ đi 1. Tìm được lũy thừa đầu tiên như vậy rồi thì mọi lũy thừa có số mũ là bội của số mũ đầu tiên cũng thế. Đó chính là bát súp ở nhịp 4, rồi ở nhịp 8, 12 và 16. Vì sao ông biết thì ông không nói. "Tôi sẽ gửi ông phần chứng minh," ông viết, "nếu không sợ dài quá." Các vòng bằng nhau trong truyện này là một cách chứng minh.

*Nguồn: D. Pengelley, "How did Fermat discover his theorem?", 2025, arXiv:2502.11165, có bản dịch từ "Oeuvres de Fermat", tập 2.*
