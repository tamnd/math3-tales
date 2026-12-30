---
title: Nhân bằng bảng giờ
form: 2
quote: "Súp ra đúng giờ. Tại phiến đá nó đến sớm đấy chứ."
by: "Bà bếp, trong giấy nhắn gửi nhà trường"
---

Về chuyện nhảy múa, bà bếp chỉ cần biết một điều: lúc nào thì mở cửa sổ.

Cửa sổ bếp trông ra phiến đá số 9 trong sân, và vũ công nào đứng ở đó thì được đưa cho một bát súp. Nhưng người ta chỉ đứng ở đó một nhịp rồi lại đi. Tối đầu tiên, bà bếp đặt bát súp lên bệ cửa ở nhịp 9, vì phiến số 9 thì nhịp 9 là phải. Vũ công đã qua đó từ nhịp 8.

Thế là Alice chép lại hai chiếc đĩa của ổ khóa ngoài sảnh, rồi đóng tờ giấy lên tường phòng thay đồ, cạnh tấm gương. Tờ giấy ghi đường đi của vũ công số 2 trên sân mười ba phiến. Ở nhịp 0 anh đứng trên phiến 1, mỗi nhịp anh nhân với 2, và mười ba nào trọn vòng thì bỏ đi.

![Hình 1. Bảng nhịp trên tường. Dải trên xếp theo nhịp và cho biết phiến đá, dải dưới xếp theo phiến đá và cho biết nhịp.](figs/01-vi.svg)

Dải trên dành cho vũ công, người muốn biết ở nhịp 5 mình đứng đâu. Dải dưới dành cho bà bếp, người muốn biết khi nào anh đến phiến 9, và bà đọc được: nhịp 8. Nhịp ấy gọi là **chỉ số** của phiến đá, viết là $\operatorname{ind}_2(9)=8$. Số 2 nhỏ ở dưới là số trên lưng vũ công. Anh phải là một căn nguyên thủy, tức là người ghé đủ mọi phần tử khả nghịch, nếu không thì sẽ có phiến đá chẳng có chỉ số nào.

Người ta dễ tưởng chỉ số là của riêng phiến đá, giống như cân nặng của nó. Tối thứ hai, vũ công số 6 nhảy thay. Bà bếp nhìn bảng, đúng nhịp 8 thì mở cửa, chìa bát súp ra. Nhưng vũ công số 6 đi 1, 6, 10, 8, 9, nên đã qua đó từ nhịp 4. Ở nhịp 8, anh đang đứng tận phiến 3 và giơ tay chào bà. Mỗi vũ công ghé đủ sân có một bảng riêng. Chỉ số tùy vào người nhảy, vì thế số của người ấy phải được ghi kèm theo.

::: {.verse}
**Bát súp cho phiến số Chín**

| Súp thơm đặt ở bên song,
| Vừa nghe nhịp Chín, bà trông ra ngoài.
| Nhưng trên phiến Chín vắng ai,
| Một con chim sẻ đậu hoài chờ ăn.
| "Vừa xong, nhịp Tám, qua sân!"
| "Phiến tên là Chín, chín lần mới qua!"
| Súp trong tay đã nguội ra,
| Bà đem mời sẻ, thế là xong xuôi.
:::

## Cộng nhịp thì những phiến đá ra sao

Tấm bảng không chỉ giúp được việc bếp núc. Hãy chọn hai phiến đá, tra nhịp của chúng, cộng hai nhịp lại, rồi xem nhịp ấy ứng với phiến nào.

| Hai phiến đá | Nhịp của chúng | Tổng hai nhịp | Phiến đá ở nhịp ấy |
|---:|---:|---:|---:|
| 3 và 4 | 4 và 2 | 6 | 12 |
| 2 và 5 | 1 và 9 | 10 | 10 |
| 3 và 3 | 4 và 4 | 8 | 9 |
| 2 và 6 | 1 và 5 | 6 | 12 |

Dòng nào cũng vậy, cột cuối là tích của hai phiến đá. Ta chỉ cộng, thế mà tấm bảng đã nhân xong.

Đây không phải là tình cờ, vì nhịp cho biết đã nhân đôi bao nhiêu lần. Ai đứng trên phiến 3 là đã đi từ phiến 1 và nhân đôi bốn lần. Ai đứng trên phiến 4 là đã nhân đôi hai lần. Nhân hai phiến với nhau thì những lần nhân đôi gộp cả lại, bốn lần với hai lần là sáu lần. Viết bằng ký hiệu là $2^4\cdot2^2=2^{4+2}$. Dọc đường có bỏ đi những vòng mười ba thì vẫn dừng ở phiến đá ấy. Vũ công số 6 gom những thừa số 6 thay cho thừa số 2, nên trên bảng của anh phép cộng cũng đúng như thế.

Sau đó Oliver muốn tính $7\cdot8$. Hai nhịp là 11 và 3, cộng lại được 14. Nhưng bảng chỉ có đến nhịp 11. Ở trường này, ngay buổi đầu ai cũng được dạy là thừa mười ba thì bỏ. Oliver bèn bỏ mười ba, còn 1, và đọc ra phiến 2. Nhưng $7\cdot8=56$ là $4\cdot13+4$, tức là phiến 4.

Mặt số có mười ba phiến đá, nhưng điệu nhảy thì cứ sau mười hai nhịp lại về phiến 1, rồi bảng lặp lại từ đầu. Vì thế, trên bảng nhịp phải bỏ đi **mười hai**. $14-12=2$, và ở nhịp 2 là phiến 4. Phiến đá thì đếm modulo 13, còn nhịp thì đếm modulo $\varphi(13)=12$.

$$\operatorname{ind}_g(ab)\equiv\operatorname{ind}_g(a)+\operatorname{ind}_g(b)\pmod{\varphi(n)}$$

Để không bao giờ nhầm nữa, Oliver xuống bếp lấy hai chiếc khay tròn, một to một nhỏ, xâu vào cùng một chiếc ghim. Quanh vành mỗi khay, cậu viết mười hai phiến đá, không theo thứ tự lớn bé mà theo thứ tự của điệu nhảy: 1, 2, 4, 8, 3, ... Muốn nhân với 7 thì xoay khay nhỏ cho số 1 của nó nằm cạnh số 7 của khay to. Lúc ấy, cạnh mỗi số trên khay nhỏ là tích của số ấy với 7. Cạnh số 8 là số 4. Hai chiếc khay cộng nhịp hộ ta, và vì khay tròn nên mười hai nhịp thừa tự mất, chẳng cần ai nhắc.

![Hình 2. Hai chiếc khay xâu trên một chiếc ghim. Số 1 của khay nhỏ nằm cạnh số 7 của khay to. Cạnh số 8 của khay nhỏ là tích của 8 với 7, tức là 4.](figs/02-vi.svg)

## Khăn tay của ai?

Hôm thứ ba, trên phiến 5 có một chiếc khăn tay. Người ta biết khăn rơi ở nhịp 3, nhưng không ai nhớ lúc ấy người nào đang nhảy.

Vũ công số $x$ xuất phát từ phiến 1, nên ở nhịp 3 người ấy đứng ở $x\cdot x\cdot x$. Vậy phải tìm mọi $x$ sao cho $x^3\equiv5\pmod{13}$. Phương trình có lũy thừa bậc ba, trông chẳng dễ chịu gì. Tấm bảng biến nó thành chuyện đơn giản. Gọi $y$ là nhịp ứng với phiến $x$. Ba thừa số bằng nhau thì cộng ba lần cùng một nhịp, nên phiến $x^3$ ứng với nhịp $3y$. Còn phiến 5 ứng với nhịp 9. Ta cần một số $y$ mà gấp ba lên thì được 9 trên chiếc đồng hồ mười hai giờ.

Thấy ngay $y=3$. Nhưng 7 cũng được, vì 21 bỏ đi mười hai còn 9, và 11 cũng được, vì $33=24+9$. Ở các nhịp 3, 7 và 11, bảng ghi các phiến 8, 11 và 7. Chiếc khăn có thể là của ba người. Cả ba đều đến nhận.

![Hình 3. Chỗ đứng của mười hai vũ công ở nhịp 3. Họ dồn về bốn phiến đá, mỗi phiến ba người, còn tám phiến kia bỏ trống.](figs/03-vi.svg)

Hôm thứ tư lại có một chiếc trên phiến 2, cũng rơi ở nhịp 3. Phiến 2 ứng với nhịp 1. Nhưng gấp ba một số thì luôn được một bội của 3, bớt đi mười hai vẫn là bội của 3, không bao giờ thành 1. Ở nhịp 3 không ai đứng được trên phiến 2. Chiếc khăn ấy do gió thổi tới.

| Nhặt ở | Rơi lúc | Nhịp $y$ phải thỏa mãn | Vậy $y$ là | Vũ công số |
|---:|---:|---|---|---|
| phiến 5 | nhịp 3 | $3y\equiv9\pmod{12}$ | 3, 7 hoặc 11 | 8, 11 hoặc 7 |
| phiến 2 | nhịp 3 | $3y\equiv1\pmod{12}$ | không có | không ai |
| phiến 7 | nhịp 5 | $5y\equiv11\pmod{12}$ | 7 | 11 |

Ba người, không ai hay một người là do ước chung lớn nhất $d$ của số nhịp với 12. Với nhịp 3 thì $d=3$, và các vũ công đến theo từng bộ ba. Với nhịp 5 thì $d=1$, và mỗi phiến đá đón đúng một người. Nói chung, trên một phiến đá hoặc có đúng $d$ vũ công, hoặc không có ai, và chỉ $12:d$ phiến được dùng đến.

Không có bảng vẫn thử được. Những phiến được dùng đến ở nhịp 3 là những phiến có nhịp chia hết cho 3. Lấy bốn lần một nhịp như thế thì được bội của mười hai, tức là về đến nhà. Vậy $a^4\equiv1$ nghĩa là có người. Với 5 thì đúng, vì $5^4=625=48\cdot13+1$. Với 2 thì sai, vì $2^4=16$ là phiến 3.

## Đi thì nhanh, về thì chậm

Mọi chuyện đều dễ dàng, miễn là đã có người lập sẵn bảng. Cái sân lớn nhất, ở sau trường, có 101 phiến đá, và vũ công số 2 ghé đủ một trăm phiến trong đó. Ở nhịp 69 anh đứng đâu? Không cần nhảy đủ 69 nhịp. Bình phương một phiến đá thì nhịp của nó tăng gấp đôi, nên sáu lần bình phương đưa ta đến các nhịp 2, 4, 8, 16, 32 và 64. Mà $69=64+4+1$, nên ta nhân ba phiến đá ở ba nhịp ấy: $79\cdot16\cdot2=2528$, tức là phiến 3.

Bây giờ hỏi ngược lại. Vũ công số 2 đứng trên phiến 3 ở nhịp nào? Phép bình phương không giúp được gì, mà nhìn bảng của sân này cũng không thấy dấu hiệu nào. Những phiến nằm sát nhau lại có nhịp cách xa nhau.

![Hình 4. Bảng nhịp của 101 phiến đá, vẽ thành các chấm. Từ trái sang phải là phiến đá, từ dưới lên là nhịp. Phiến 2 có nhịp 1, phiến 3 có nhịp 69, phiến 4 có nhịp 2.](figs/04-vi.svg)

Chẳng lẽ phải ghi ra cả trăm nhịp? Alice tìm được cách ngắn hơn. Cô chỉ ghi mười phiến đầu tiên vào một mẩu giấy: 1, 2, 4, 8, 16, 32, 64, 27, 54, 7, ứng với các nhịp từ 0 đến 9. Rồi cô đứng ở phiến 3 và nhảy lùi, mỗi cú mười nhịp. Nhân đôi mười lần là nhân với 14, vì $2^{10}=1024$ là phiến 14, và số 65 gỡ lại được, vì $14\cdot65=910=9\cdot101+1$. Vậy mỗi cú nhảy lùi là một lần nhân với 65: từ 3 đến 94, rồi đến 50, 18, 59, 98 và 7. Số 7 có trên mẩu giấy, ở nhịp 9. Cô đã nhảy sáu cú, nên nhịp cần tìm là $6\cdot10+9=69$.

Cách này không thể trượt. Nhịp nào dưới 100 cũng gồm hàng chục và hàng đơn vị. Nhảy lùi nhiều nhất chín cú là hết hàng chục, phần còn lại đã có trên mẩu giấy. Hai mươi lần xem làm thay việc của một trăm lần. Với một triệu phiến đá thì cần khoảng hai nghìn lần, tức là gấp đôi căn bậc hai.

![Hình 5. Một trăm nhịp xếp thành bàn cờ. Mẩu giấy là hàng màu xanh dưới cùng. Những cú nhảy mười nhịp đi thẳng xuống theo một cột cho đến khi chạm hàng ấy.](figs/05-vi.svg)

## Một bí mật gọi to giữa sân

Đi thì nhanh mà về thì chậm, điều ấy cũng có chỗ dùng. Alice đứng ở đầu sân, Oliver đứng ở cuối sân, và hai bạn muốn thống nhất với nhau một con số bí mật. Ở giữa là bà Lennadom, bà chủ trường cao và thẳng, người không bỏ sót một tiếng nào.

Hai bạn chọn mặt số 23 phiến đá với vũ công số 5, và nói to như thế. Alice nghĩ đến nhịp 6 nhưng giữ kín. Cô chỉ gọi to chỗ đứng của vũ công số 5 ở nhịp ấy: phiến 8. Oliver giữ kín nhịp 15 và gọi to phiến 19. Rồi mỗi người lấy số của bạn mình làm một vũ công mới. Alice cho vũ công số 19 nhảy 6 nhịp của cô, Oliver cho vũ công số 8 nhảy 15 nhịp của cậu, và cả hai cùng đến phiến 2. Cũng phải thôi: sáu lần mười lăm thừa số 5 thì bằng mười lăm lần sáu thừa số 5.

$$19^6\equiv8^{15}\equiv5^{6\cdot15}\equiv2\pmod{23}$$

![Hình 6. Điều gì được gọi to, điều gì được giữ kín. Bà Lennadom nghe thấy 23, 5, 8 và 19. Nhịp 6, nhịp 15 và phiến 2 thì không ai nói ra.](figs/06-vi.svg)

Bà Lennadom nghe được 8 và 19, bèn nhân hai số ấy với nhau. Kết quả là phiến 14. Nhưng nhân hai phiến đá thì chỉ là cộng hai nhịp, $6+15$, trong khi ở đây hai nhịp được nhân với nhau. Muốn thế, bà phải biết chính một trong hai nhịp ấy, tức là phải tìm một chỉ số.

Với 23 phiến đá, bà lập xong bảng trên tay áo trong hai phút, và chỗ bánh quy mà bí mật kia nói đến đã hết sạch trước buổi tối. Nhưng hãy cho số phiến đá là một số nguyên tố có 600 chữ số. Khi ấy, gọi to một phiến đá tốn vài nghìn phép nhân. Còn đường về, nếu nhảy lùi như Alice, sẽ cần một số bước dài khoảng 300 chữ số, và những cách hay hơn mà người ta đã tìm ra vẫn chậm hơn mức dùng được rất nhiều. Có đường về nào nhanh không? Chưa ai biết đường nào, và cho đến năm 2026 cũng chưa ai chứng minh được là không có. Bí mật ấy dựa trên một niềm tin, và ta nên nhớ như vậy.

## Con đường đã đi

![Hình 7. Tấm bảng nhịp và những việc nó làm được.](figs/07-vi.svg)

::: {.verse}
**Hỏi xuôi, hỏi ngược**

| Biết rồi nhịp, hỏi phiến nào,
| Bình phương mấy lượt là vào tới nơi.
| Biết rồi phiến, hỏi nhịp thôi,
| Dò trăm phiến đá, rã rời đôi chân.
| Ghi mười bước nhỏ ở sân,
| Rồi lùi mười nhịp một lần mà đi.
| Phiến nào trùng phiến đã ghi,
| Đếm xem mấy lượt, nhịp thì hiện ra.
:::

Hôm thứ năm, bà Lennadom gỡ tấm bảng xuống. Bọn trẻ sắp đến, bốn mươi tám em, mỗi em ứng với một phần tử khả nghịch của mặt số 65 phiến đá, mà trên mặt số ấy chẳng ai ghé đủ được, nên không lập được bảng như thế. Các em sẽ cùng xuất phát từ phiến 1, mỗi em một số khác nhau trên lưng. Bà bếp chỉ có một chiếc chuông, và bà không định rung nó bốn mươi tám lần. Đến nhịp nào thì tất cả các em cùng ở nhà?

## Bí mật toán học

> **Chỉ số.** Cho $g$ là một căn nguyên thủy modulo $n$ và $a$ là một phần tử khả nghịch. **Chỉ số** $\operatorname{ind}_g(a)$ là số $k$ duy nhất thỏa mãn $0\le k<\varphi(n)$ và $g^k\equiv a\pmod n$. Nó còn được gọi là **logarit rời rạc** của $a$. Các quy tắc sau đúng modulo $\varphi(n)$:
>
> $$\begin{gathered}\operatorname{ind}_g(ab)\equiv\operatorname{ind}_g(a)+\operatorname{ind}_g(b)\\\operatorname{ind}_g(a^m)\equiv m\cdot\operatorname{ind}_g(a)\end{gathered}$$
>
> **Khi nào lũy thừa rơi vào một phiến đá.** Cho $d$ là ước chung lớn nhất của $k$ và $\varphi(n)$. Phương trình $x^k\equiv a\pmod n$ có nghiệm khi và chỉ khi
>
> $$a^{\varphi(n)/d}\equiv1\pmod n,$$
>
> và khi đó nó có đúng $d$ nghiệm. Số $a$ như vậy gọi là **thặng dư bậc $k$**. Có $\varphi(n)/d$ số như vậy.

Trong mấy dòng này có hai môđun khác nhau. Phiến đá thì đếm modulo $n$, còn nhịp thì đếm modulo $\varphi(n)$. Với $k=2$ và $n=p$ là số nguyên tố lẻ thì $d=2$, nên đúng một nửa số phần tử khả nghịch là số chính phương modulo $p$. Cách làm với mẩu giấy tên là **bước nhỏ, bước khổng lồ** (baby-step giant-step), và nó cần khoảng $2\sqrt{\varphi(n)}$ phép nhân.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉ số | Nhịp mở cửa sổ bếp | Đổi một phiến đá thành số mũ |
| Tích thành tổng | Hai chiếc khay trên một chiếc ghim | Nhân, và giải phương trình |
| Nhịp đếm modulo $\varphi(n)$ | Mười ba phiến đá, mười hai nhịp | Tránh cái bẫy của Oliver |
| Có $d$ nghiệm hoặc vô nghiệm | Ba người nhận một chiếc khăn | Biết $x^k\equiv a$ có giải được không |
| Bước nhỏ, bước khổng lồ | Mẩu giấy ghi mười phiến đá | Tìm nhịp mà không cần cả bảng |
| Đi nhanh, về chậm | Phiến đá gọi to giữa sân | Hẹn một bí mật trước mặt mọi người |

## Thử nghĩ xem

1. Tra nhịp của phiến 10 và phiến 12 trên bảng của vũ công số 2. Theo bảng, $10\cdot12$ là phiến nào?
2. Trên phiến 8 có một chiếc khăn rơi ở nhịp 3. Hãy thử bằng $a^4\equiv1$ xem có vũ công nào đánh rơi được nó không.
3. Trên mặt số 23 phiến đá, Alice lấy nhịp 3 thay cho nhịp 6. Oliver vẫn gọi to 19. Alice gọi số nào, và bí mật là số nào?

::: {.answers}
**Lời giải.** 1. Hai nhịp là 10 và 6. Tổng là 16, bỏ mười hai còn 4. Ở nhịp 4 là phiến 3, và đúng là $120=9\cdot13+3$. 2. $8^2=64$ là 12, và $12^2=144$ là 1. Vậy là có, và chiếc khăn có thể là của ba người: vũ công số 2, số 5 và số 6. 3. Cô gọi $5^3=125$, tức là phiến 10. Bí mật là $19^3$, tức là phiến 5.
:::

## Ghi chú lịch sử

**Một tấm bảng giống bảng logarit.** Từ "chỉ số" (index) có trong cuốn "Disquisitiones Arithmeticae" của Carl Friedrich Gauss, in năm 1801. Ông lấy một căn nguyên thủy làm cơ số và gọi số mũ của một số là chỉ số của nó. Chính ông nói bảng ấy dùng để làm gì: với các số modulo một số nguyên tố, nó giúp ta gần giống như bảng logarit giúp ta trong số học thông thường, vì ở đó tích cũng thành tổng. Ví dụ của ông là môđun 19 với cơ số 2. Gauss không kể ở nhà ông có cửa sổ bếp nào không, nhưng có bảng của ông thì bà bếp đã mở cửa đúng nhịp.

*Nguồn: C. F. Gauss, "Disquisitiones Arithmeticae", mục 57 và 58, bản dịch tiếng Anh trên Wikisource.*

**Hai người và một người nghe.** Năm 1976, Whitfield Diffie và Martin Hellman công bố cách mà Alice và Oliver đã dùng để tìm ra phiến đá chung. Bài báo mở đầu bằng câu: hôm nay chúng ta đang đứng trước ngưỡng một cuộc cách mạng trong ngành mật mã. Hai ông nêu ví dụ với một số nguyên tố viết bằng 200 chữ số 0 và 1: người gọi chỉ cần nhiều nhất 400 phép nhân, còn người muốn đi ngược lại bằng cách tốt nhất lúc ấy thì cần khoảng $10^{30}$ phép tính. Nhưng họ cũng nói rõ là chưa chứng minh được rằng người nghe buộc phải đi con đường dài. Vậy là sự an toàn của những con số gọi to giữa sân đã là một niềm tin ngay từ ngày đầu.

*Nguồn: W. Diffie và M. Hellman, "New Directions in Cryptography", IEEE Transactions on Information Theory 22 (1976), trang 644 đến 654.*
