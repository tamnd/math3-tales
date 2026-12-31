---
title: Cái gì là ô chuồng
form: 2
quote: "Xin đừng cắt tem. Nếu không nhịn được thì xin đừng bắt đầu từ con tem mới."
by: "Giấy dán ở quầy của bưu điện nhỏ nhất Quần đảo"
---

Không có tường thì cái gì là ô? Sáng thứ Hai, câu hỏi ấy được trả lời bằng một cái hắt xì.

Nhà in vừa gửi con tem mới sang. Tem khá to, hình vuông mỗi cạnh ba xentimét, in hình một chú bồ câu ngoảnh mặt sang trái. Ông Gurrisk đặt tem lên quầy rồi cúi xuống, tay còn cầm cái bánh, để xem chú này có phải người quen không. Giấy thì bụi, mà ông vừa cắn một miếng.

::: {.verse}
**Cái hắt xì**

| Ông vừa cắn miếng bánh
| Thì cái mũi ngứa ran.
| Hắt xì! Miếng bánh ngọt
| Thoắt một cái, bay tan.
|
| Mười mẩu rơi trên tem,
| Thích đâu thì nằm đấy.
| Chẳng mẩu nào xin phép,
| Con tem đành chịu vậy.
:::

Ông Gurrisk không bỏ phí vụn bánh bao giờ. Ông có cái kẹp nhỏ để nhặt, mở hết cỡ được một xentimét rưỡi. Hai mẩu cách nhau không quá chừng ấy thì ông gắp được cả đôi một lượt, và ông thích mở đầu bằng một đôi. "Lúc nào cũng có hai mẩu đủ gần," ông hỏi, "hay từ trước đến nay tôi chỉ gặp may?"

![Hình 1. Mười mẩu vụn trên con tem, và cái kẹp mở được 1,5 cm.](figs/01-vi.svg)

## Ba cách cắt một con tem

Cô bé Alice bảo đây là việc của nguyên lý Dirichlet. Vật thì có rồi, là các mẩu vụn. Nhưng còn ô ở đâu? Cô chưa hỏi dứt câu thì Oliver đã tìm được cái kéo.

Cậu cắt con tem thành mười mảnh, hai hàng, mỗi hàng năm mảnh, cẩn thận đến mức thè cả lưỡi. Rồi cậu nhìn: mỗi mảnh có đúng một mẩu vụn. Mười mẩu trong mười mảnh thì không mẩu nào phải ở chung, và nguyên lý im lặng. Cậu đã cắt nhiều nhát quá.

Cậu lấy con tem thứ hai, đặt các mẩu vụn về đúng chỗ cũ, rồi cắt ngang thành chín dải, mỗi dải cao một phần ba xentimét. Lần này thì phải có hai mẩu ở chung, và còn có đến mấy đôi như thế. Có một đôi nằm sát nhau. Nhưng một đôi khác lại nằm gần hai đầu dải, cách nhau hơn hai xentimét. Mỗi dải dài ba xentimét, nên hai mẩu chung một dải vẫn có thể quá xa đối với cái kẹp, và sau cái hắt xì tới, biết đâu đôi nào cũng xa như thế.

Con tem thứ ba, cậu cắt thành chín hình vuông cạnh một xentimét, rồi xếp lại như bức tường của nhà bồ câu. Có mười mẩu vụn và chín hình vuông, nên có hai mẩu nằm trong cùng một hình vuông. Hai mẩu ấy xa nhau được đến đâu? Trong một hình vuông, đoạn thẳng dài nhất đi từ góc này sang góc đối diện. Theo định lý Pythagoras, bình phương độ dài ấy bằng tổng các bình phương của hai cạnh, vậy đoạn ấy dài

$$\sqrt{1^2+1^2}=\sqrt2,$$

chưa đến $1{,}42$ xentimét. Cái kẹp mở được $1{,}5$. Vậy lúc nào cũng có hai mẩu gắp được cùng một lượt, dù ông có hắt xì kiểu gì.

![Hình 2. Vẫn mười mẩu vụn ấy, với ba cách cắt. Những mẩu ở chung một mảnh được tô màu cam. Đoạn thẳng nối hai mẩu chung một dải mà cách nhau quá xa. Số hình vuông bằng số dải, nhưng hình vuông thì chiều nào cũng ngắn.](figs/02-vi.svg)

| Cách cắt | Có buộc phải có hai mẩu ở chung không? | Ở chung thì biết được gì? |
|---|---|---|
| Mười mảnh | Không | Chẳng biết gì, vì không mẩu nào phải ở chung |
| Chín dải | Có | Cách nhau có thể đến 3 cm, xa quá |
| Chín hình vuông | Có | Cách nhau nhiều nhất 1,42 cm |

Công việc là như thế. Bản thân nguyên lý chỉ dài một dòng. Cái phải *tìm* là các ô, và chúng phải đạt hai điều cùng một lúc. Số ô phải ít hơn số vật. Và hễ hai vật ở chung một ô thì ta suy ra ngay được điều muốn biết.

Có một mẩu vụn gây rắc rối. Mẩu ấy nằm ngay trên đường cắt giữa hai hình vuông, và Oliver hỏi phải tính vào bên nào. Bên nào cũng được, Alice đáp, nhưng chỉ một bên thôi. Hình vuông tính cả viền thì đường chéo vẫn dài như thế, nên câu trả lời vẫn đúng.

![Hình 3. Một hình vuông trong cách cắt cuối. Hai mẩu nằm trong đó xa nhau nhiều nhất bằng khoảng cách giữa hai góc đối diện.](figs/03-vi.svg)

Ta chưa chứng tỏ rằng $1{,}42$ là con số tốt nhất cho mười mẩu vụn. Với cái kẹp thì như thế đã đủ.

## Những cái ô là dây xích

Bưu điện bán hai mươi loại tem, giá 1, 2, 3 xu và cứ thế đến 20 xu. Có một bà mua mười một con tem để dán vào sưu tập, mỗi con một loại, và ông Gurrisk bảo bà rằng trong đó thế nào cũng có hai con mà giá con đắt gấp giá con rẻ một số nguyên lần. Ai sưu tập mà mua mười một con, ông cũng nói thế, và đến giờ lần nào cũng đúng. Chẳng hạn với 4 và 12: ba con tem 4 xu vừa bằng một con 12 xu. Ta nói 4 là **ước** của 12.

Có phải lúc nào cũng thế không? Vật là mười một con tem. Hai con đã chung ô thì ta muốn số này là ước của số kia. Vậy ta cần những nhóm số mà trong đó, lấy *hai số nào* cũng có một số là ước của số còn lại. Ba số 3, 6 và 12 là một nhóm như thế. Dựng thêm những nhóm khác không khó: bắt đầu từ một số lẻ rồi cứ nhân đôi. Từ 3 ta được 3, 6 và 12. Số tiếp theo là 24, mà tem 24 xu thì không có. Trong dây xích này, mỗi số là ước của mọi số đứng sau, vì mỗi bước chỉ làm số ấy lớn gấp đôi.

Số nào từ 1 đến 20 cũng nằm trong một dây như thế. Cứ chia đôi chừng nào còn chia được, ta sẽ đến số lẻ mở đầu dây của nó: 20, 10, 5. Dưới 20 có mười số lẻ, vậy có mười dây xích. Mười một con tem vào mười dây, hai con ở chung một dây, và số nhỏ là ước của số lớn.

![Hình 4. Các số từ 1 đến 20 xếp thành mười dây xích. Mỗi dây bắt đầu từ một số lẻ rồi nhân đôi dần.](figs/04-vi.svg)

Các ô này không to bằng nhau. Dây của số 1 có năm số, dây của số 13 chỉ có mỗi mình 13. Không sao cả, vì nguyên lý chỉ hỏi có bao nhiêu ô. Còn với mười con tem thì lời hứa không giữ được. Nếu bà khách lấy 11, 12, 13 và cứ thế đến 20 thì không số nào là ước của số nào, vì chỉ riêng hai lần số nhỏ nhất đã là 22.

## Những cái ô cho các tổng

Thư rời đảo theo từng bó chín lá. Ngày nào ông Gurrisk cũng ghi số thư gửi đến, và ông có một điều ước: có vài ngày liền nhau mà thư của những ngày ấy gộp lại bó vừa hết, không thừa lá nào. Chỉ một ngày thôi cũng được, nếu thư của riêng ngày ấy bó vừa hết. Cứ trong chín ngày, ông bảo, thế nào cũng có một **quãng** ngày như vậy. Đó chỉ là điều ước, hay lúc nào cũng thành?

Hãy xem một bưu điện nhỏ hơn trước, với năm ngày và mỗi bó năm lá. Năm ngày ấy có 3, 4, 3, 1 và 2 lá thư. Lẽ thường thì coi các ngày là bồ câu. Nhưng biết rằng có hai ngày cùng được 3 lá thư thì ta chẳng biết thêm gì về một quãng ngày nào. Vì thế ta lấy thứ khác, là các **tổng dồn**, còn gọi là tổng tích lũy: từ đầu đến giờ đã có bao nhiêu lá? Lúc đầu là 0, sau một ngày là 3, sau hai ngày là 7. Có 7 lá thì bó được một bó năm, còn thừa 2 lá. Số 2 ấy là **số dư**.

| Sau ngày thứ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Số thư đến lúc ấy | 0 | 3 | 7 | 10 | 11 | 13 |
| Số dư khi bó năm | 0 | 3 | 2 | 0 | 1 | 3 |

Có sáu tổng, mà số dư chỉ có năm loại, từ 0 đến 4. Vậy có hai tổng cùng số dư. Ở đây 3 và 13 cùng dư 3. Số thư đến trong quãng ở giữa là $13-3=10$, và 3 lá thừa đã biến mất, vì cả hai tổng đều có chúng. Vậy từ ngày thứ hai đến ngày thứ năm có mười lá thư, vừa đúng hai bó. Còn có cả đôi thứ hai: 0 và 10 cùng dư 0, nên ba ngày đầu cũng vừa đúng hai bó. Nguyên lý hứa có một đôi, và có thể có nhiều hơn.

![Hình 5. Các tổng dồn trên một con đường. Giữa hai tổng có cùng số dư, như 3 và 13 hay 0 và 10, là những bó trọn vẹn.](figs/05-vi.svg)

Với chín ngày thì cũng vậy. Có mười tổng, vì lúc đầu cũng tính, và có chín số dư, từ 0 đến 8. Hai tổng có chung một số dư, và thư của những ngày ở giữa bó vừa hết thành từng bó chín. Vậy điều ước của ông Gurrisk thành sự thật trong chín ngày bất kỳ, và đến ngày thứ mười ông lại có thể ước tiếp.

Vậy có hai thứ phải chọn, chứ không chỉ có ô. Câu hỏi nhắc đến các ngày, còn thứ được ta xếp vào ô lại là các tổng.

## Mười gói hàng trên cân

Trên giá còn một điều bất ngờ nữa. Có mười gói hàng nặng khác nhau, gói nào cũng nặng một số gam nguyên và không quá 100. Có thể đặt vài gói lên đĩa cân bên trái, vài gói khác lên đĩa bên phải, sao cho cân thăng bằng không? Một gói có thể nặng đến một trăm mức khác nhau, nên mười gói trông có vẻ quá ít.

Lần này bồ câu là các *nhóm* gói hàng. Muốn lập một nhóm, ta trả lời có hoặc không cho từng gói, nên theo quy tắc nhân ở Chương 1 thì có $2^{10}=1024$ nhóm, bỏ nhóm rỗng đi còn $1023$. Ô là khối lượng của các nhóm. Nhóm nặng nhất có thể có là $91+92+\dots+100=955$ gam, nhóm nhẹ nhất cũng được ít nhất 1 gam. Vậy có nhiều nhất $955$ ô cho $1023$ nhóm. Phải có hai nhóm khác nhau mà nặng bằng nhau.

Hai nhóm ấy có thể có chung một gói, mà một gói thì không nằm trên cả hai đĩa được. Giả sử nhóm 7, 20, 31 và nhóm 20, 38 nặng bằng nhau, đều là $58$ gam. Bỏ gói 20 khỏi cả hai, phần còn lại vẫn thăng bằng: 7 và 31 một bên, 38 một bên. Cứ như thế ta bỏ được hết các gói chung. Không đĩa nào bị bỏ trống, vì nếu một đĩa không có gì thì đĩa kia cũng phải nặng 0 gam, và khi ấy hai nhóm vốn chỉ là một.

![Hình 6. Hai nhóm nặng bằng nhau có chung một gói. Bỏ gói ấy ở cả hai bên, cân vẫn thăng bằng.](figs/06-vi.svg)

Vậy chắc chắn có cách làm cho cân đứng yên. Chứng minh không nói phải chọn những gói nào, và đến lúc lên đèn Oliver vẫn còn đang thử.

## Con đường đã đi

![Hình 7. Con đường của truyện này. Ô chưa được thì quay lại chọn ô khác.](figs/07-vi.svg)

Ba con tem đã nát vụn, và Alice ghi lên túi giấy đựng bánh xem chúng đã giúp được việc gì.

::: {.verse}
**Cái gì là ô?**

| Ô khi là mảnh tem vuông,
| Khi là số lẻ dẫn đường nhân đôi,
| Khi là số lá thừa thôi,
| Khi là con số cân rồi ghi ra.
| Ô nhiều, mỗi mẩu một nhà,
| Ô dài, hai mẩu vẫn là xa nhau.
| Ít ô, và nghĩ cho sâu:
| Hai con chung chỗ là câu trả lời.
:::

Con tem thì có góc, dãy số thì có số đứng đầu, nên cái kéo biết phải bắt đầu từ đâu. Ngoài kia, ngọn hải đăng lóe lên lần đầu trong buổi tối. Một phút sau đèn lại lóe, nhưng về một hướng khác. Luồng sáng của đèn đi theo vòng tròn. Một vòng tròn có cắt thành ô được không?

## Bí mật toán học

> **Cách dùng nguyên lý.** Chọn vật và chọn ô sao cho số vật nhiều hơn số ô, và sao cho điều cần chứng minh đúng với hai vật bất kỳ trong cùng một ô.
>
> **Điểm trong hình vuông.** Trong 10 điểm của một hình vuông cạnh 3 có hai điểm cách nhau nhiều nhất $\sqrt2$.
>
> **Ước số.** Trong $n+1$ số khác nhau lấy từ $1,2,\dots,2n$ có hai số mà số này là ước của số kia. Các ô là $n$ dây xích $m,2m,4m,\dots$ với $m$ lẻ.
>
> **Một quãng có tổng chia hết.** Cho $a_1,\dots,a_n$ là các số nguyên. Khi đó có một quãng số liền nhau $a_{i+1}+\dots+a_j$ chia hết cho $n$. Vật là $n+1$ tổng dồn $s_0=0$ và $s_k=a_1+\dots+a_k$, ô là $n$ số dư.
>
> **Hai tổng bằng nhau.** Trong 10 số nguyên khác nhau từ 1 đến 100 có hai nhóm không chung số nào, có tổng bằng nhau, và không nhóm nào rỗng.

Cách đọc các ký hiệu: một quãng có thể chỉ gồm một số. $s_k$ là tổng của $k$ số đầu tiên, và $s_j-s_i$ là tổng của quãng từ chỗ $i+1$ đến chỗ $j$. Chẳng hạn với số thư 3, 4, 3, 1, 2 thì $s_1=3$, $s_5=13$ và $s_5-s_1=4+3+1+2=10$. Nói $a$ là ước của $b$, hay $b$ chia hết cho $a$, nghĩa là $b$ bằng một số nguyên lần $a$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chọn ô | Ba con tem và một cái kéo | Phần việc thật sự của phần lớn bài toán |
| Ít ô, và chiều nào cũng ngắn | Chín hình vuông chứ không phải chín dải | Phải ở chung, và đã ở chung thì ở gần nhau |
| Vật nằm trên đường cắt | Mẩu vụn giữa hai hình vuông | Cho vào một ô, bên nào cũng được |
| Dây xích nhân đôi | 3, 6, 12 | Tìm một số là ước của số khác |
| Tổng dồn | Con đường của những lá thư | Tìm một quãng có tổng chia hết |
| Lấy nhóm làm bồ câu | Có hay không cho từng gói | Ít vật mà lập được rất nhiều nhóm |

## Thử nghĩ xem

1. Năm mẩu vụn nằm trên một cái bánh quy vuông cạnh một xentimét. Hãy chỉ ra rằng có hai mẩu cách nhau nhiều nhất $0{,}71$ xentimét.
2. Hãy tìm tám ngày mà không có quãng ngày nào bó vừa hết thành từng bó chín. Vì sao điều này không trái với lời ông Gurrisk?
3. Trong mười một số khác nhau từ 1 đến 20, lúc nào cũng có một số là ước của số khác. Hãy tìm mười số từ 1 đến 20, không phải các số từ 11 đến 20, sao cho không số nào là ước của số nào.

::: {.answers}
**Lời giải.** 1. Cắt bánh thành bốn hình vuông cạnh nửa xentimét. Năm mẩu trong bốn hình vuông thì có hai mẩu ở chung. Đường chéo của hình vuông ấy bằng nửa $\sqrt2$, tức là chưa đến $0{,}71$. 2. Tám ngày, mỗi ngày một lá thư. Quãng nào cũng có nhiều nhất tám lá, nên không bao giờ đủ một bó chín. Ông Gurrisk nói về chín ngày: tám ngày thì chỉ có chín tổng, và chín số dư đủ cho mỗi tổng một số. 3. Chẳng hạn 6, 7, 8, 9, 10, 11, 13, 15, 17, 19. Hai lần 6 là 12, rồi 7 và 14, 8 và 16, 9 và 18, 10 và 20: không số gấp đôi nào có mặt, mà ba lần 6 là 18 cũng không có. Mỗi dây trong mười dây xích góp đúng một số.
:::

## Ghi chú lịch sử

**Câu trả lời sau bát súp.** Mùa hè năm 1959, Paul Erdős ăn trưa với một cậu bé tên là Pósa, chưa đầy mười hai tuổi, và đố cậu một câu. Lấy $n+1$ số nguyên khác nhau từ 1 đến $2n$. Vì sao có hai số không có ước chung nào ngoài 1? Trước kia chính Erdős phải mất chừng mười phút mới nghĩ ra. Pósa ăn xong bát súp rồi nói: có hai số liền nhau. Các ô trong câu trả lời này là các cặp 1 và 2, 3 và 4, cứ thế tiếp, như với những chiếc vòng ở Truyện 4.1. Erdős nói thêm rằng $n$ số thì không đủ, vì có thể lấy toàn số chẵn.

*Nguồn: Paul Erdős, "Child prodigies" (1971), bản đánh máy trong bộ sưu tập các bài viết của ông ở Viện Rényi, Budapest.*
