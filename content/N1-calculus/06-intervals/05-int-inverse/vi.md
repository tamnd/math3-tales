---
title: Đường xuống cũng là đường lên
form: 2
quote: "Độ cao thì đúng, súp cũng đúng. Riêng chỗ ngồi thì có tới ba ý kiến."
by: "Giáo sư Abel, tay cầm thìa"
---

Đơn gọi món rất rõ ràng: súp cho một người, ở độ cao một nghìn mét. Chính tai bác Imsoll nghe tiếng gọi từ trong sương. Bác bưng nồi, mở cửa lều, nhìn tấm biển đồng ghi 1000 m: thế là đã đến nơi. Giáo sư Abel thì không có ở đó.

Lúc ấy bác mới nhớ ra con đường ở độ cao một nghìn mét tới ba lần. Bác đi xuống trong sương, đến chỗ một nghìn mét gần nhất, cách lều 570 mét, và cất tiếng gọi. Ở đó có một cây kế gai. Bác đi tiếp đến chỗ cuối cùng. Giáo sư đang ngồi trên một tảng đá, cao kế đặt trên đầu gối, chỉ đúng 1000 không sai một mét. Theo đường đi thì chỗ này cách lều hơn một kilômét, nhưng đường lắm khúc quanh, còn tiếng gọi thì đi thẳng.

"Đúng chỗ tôi đã nói còn gì," ông bảo rồi nhúng thìa vào nồi. Súp đã nguội từ chỗ cây kế gai.

::: {.verse}
**Súp cho một người**

| "Tôi đang ở một nghìn đây!"
| Súp còn nghi ngút, bưng ngay ra ngoài.
| Nghìn thứ nhất: chẳng thấy ai,
| Nghìn sau: chỉ một bông gai đón mời.
| Nghìn thứ ba: đúng có người,
| Cầm thìa húp thử rồi cười: "Nguội tanh."
:::

## Đọc từ phải sang trái

Vẫn gọi $h(x)$ là độ cao của con đường ở cách cây cầu $x$ mét. Ta có thể viết thành một bảng, bên trái là chỗ, bên phải là độ cao. Ai biết chỗ thì đọc từ trái sang phải và được đúng một độ cao. Giáo sư lại đòi điều ngược lại: ông cho độ cao và muốn có chỗ. Thế là phải đọc từ phải sang trái, mà ứng với 1000 có tới ba chỗ:

$$h(1056{,}25)=1000,\qquad h(1550)=1000,\qquad h(2120)=1000$$

Hỏi một câu mà có ba câu trả lời thì không gọi được súp. Một bảng chỉ đọc ngược được khi ở cột bên phải không có số nào xuất hiện hai lần. Khi đó mỗi độ cao có mặt trong bảng ứng với đúng một chỗ, và hàm số mới này gọi là **hàm ngược** của $h$. Người ta viết $h^{-1}$, đọc là "hàm ngược của h" hoặc "h mũ trừ một".

Hai bên bèn thỏa thuận. Từ nay giáo sư chỉ được gọi từ phần đường phía trên chỗ trũng, tức là từ $x=1800$ trở đi. Ở đó đường cao 974 mét, và từ đó chỉ có lên, đến 1300 mét ở nhà nguyện. Trên phần này không độ cao nào gặp lại lần thứ hai. Vậy phần này có hàm ngược:

| Độ cao gọi lên | 980 m | 1000 m | 1100 m | 1200 m | 1300 m |
|---|---:|---:|---:|---:|---:|
| Chỗ (gần đúng) | 1925 m | 2120 m | 2543 m | 2859 m | 3200 m |

Ai lấy căn bậc hai cũng bỏ bớt một phần như thế. Hàm số $x^2$ nhận giá trị 4 hai lần, tại 2 và tại $-2$. Nếu chỉ giữ lại những $x$ từ 0 trở lên thì còn một câu trả lời, và ta gọi đó là $\sqrt4$.

![Hình 1. Trên cả con đường, độ cao 1000 dẫn đến ba chỗ. Phía trên chỗ trũng, tức là bên phải vạch xám, mỗi độ cao chỉ dẫn đến một chỗ.](figs/01-vi.svg)

## Có phải lúc nào cũng đi lên không?

Một hàm số gọi là **đồng biến** (hay tăng ngặt) nếu cứ bước sang phải thì giá trị lớn lên: từ $x<y$ suy ra $h(x)<h(y)$. Khi đó không giá trị nào gặp lại lần thứ hai, và có hàm ngược. Nếu cứ bước sang phải thì giá trị nhỏ đi, hàm số gọi là **nghịch biến**, và cũng tốt như thế.

Nhưng có bắt buộc phải vậy không? Một con đường khôn khéo có thể vừa lên vừa xuống mà không lặp lại độ cao nào không? Giả sử có con đường như thế, liền một mạch và không nhảy bậc. Khi đó ở đâu đó đường lên rồi xuống, hoặc xuống rồi lên. Xét trường hợp đầu. Có một chỗ ở giữa cao hơn một chỗ bên trái và một chỗ bên phải. Chọn một độ cao thấp hơn chỗ ở giữa một chút, nhưng vẫn cao hơn hai chỗ kia. Theo định lý ở truyện 6.1, lúc đi lên đường phải qua độ cao ấy. Cũng theo định lý đó, lúc đi xuống đường lại qua lần nữa. Thế là hai lần. Trường hợp sau cũng vậy, chỉ lộn ngược lại.

Vậy một con đường liền một mạch, không nhảy bậc, chỉ tránh được lặp lại khi lúc nào cũng lên, hoặc lúc nào cũng xuống. Đường có nhảy bậc thì khác. Đi lên từ 0 đến 1, nhảy lên gần 4, rồi đi xuống 3: bạn đã vừa lên vừa xuống mà không độ cao nào gặp hai lần.

![Hình 2. Bên trái: cái gò không nhảy bậc thì có độ cao gặp hai lần. Bên phải: được nhảy bậc thì có thể vừa lên vừa xuống mà không lặp lại gì.](figs/02-vi.svg)

## Một tờ giấy gói bơ

Alice vẽ đường cong $x^2$, với $x$ từ 0 đến 1,5, lên tờ giấy gói bơ, vì giấy ấy nhìn xuyên qua được. Hàm ngược đổi chỗ hai số của mỗi điểm: từ $(1{,}2;\,1{,}44)$ thành $(1{,}44;\,1{,}2)$. Cô bé gập tờ giấy theo đường xiên đi qua các điểm $(1;1)$ và $(2;2)$, tức là đường thẳng $y=x$, rồi miết. Nét bút chì in sang phía bên kia, và ở đó hiện ra đường cong $\sqrt x$. Đồ thị của hàm ngược là **ảnh trong gương** của đồ thị ban đầu, tức là đối xứng với nó qua đường thẳng $y=x$, và không ai phải tính gì cả.

![Hình 3. Đường cong $x^2$ và ảnh trong gương của nó, đường cong $\sqrt x$. Đường nét đứt là nếp gấp.](figs/03-vi.svg)

Trên tờ giấy còn thấy một điều nữa. Nếu tại một điểm đường này dốc thì tại điểm đối xứng đường kia thoải, và ngược lại. Với bác Imsoll, điều này rất đáng để ý. Ở khúc dốc nhất, một mét độ cao chỉ ứng với chừng 3 mét đường. Ngay phía trên chỗ trũng, nơi đường gần như bằng phẳng, một mét độ cao ứng với 50 mét đường. Giả sử cao kế sai nửa mét. Ở khúc dốc, bác Imsoll sẽ tìm thấy giáo sư trong vòng 2 mét. Ở gần chỗ trũng, bác phải bưng nồi súp đi tìm suốt một quãng 25 mét. Nơi nào mặt đất bằng phẳng, biết độ cao chẳng giúp bạn biết mình ở đâu.

Oliver nhìn ký hiệu $h^{-1}$ và tưởng là "1 chia cho $h$". Cậu tính $\frac{1}{h(1000)}=\frac1{990}$ rồi đi tìm giáo sư ở cách cây cầu một milimét. Số $-1$ nhỏ ấy là một ký hiệu dễ gây nhầm, nhưng đã có từ lâu. $h^{-1}(1000)$ là chỗ có độ cao 1000. Với $f(x)=x^3$ thì $f^{-1}(8)$ là 2, còn $\frac1{f(8)}$ là $\frac1{512}$.

## Cao kế phải đọc kỹ đến đâu?

Con đường không nhảy bậc. Thế chiều ngược lại có nhảy bậc không? Hai lần gọi báo hai độ cao gần như nhau thì hai chỗ có gần như nhau không?

Ta chơi lại cuộc cá cược một lần nữa, lần này chỗ và độ cao đổi vai cho nhau. Bác Imsoll muốn tìm sai chưa đến 50 mét đường. Vậy giáo sư phải đọc cao kế kỹ đến đâu? Giả sử chỗ đúng là 2120, ở độ cao 1000. Hãy đi 50 mét về mỗi phía:

| Chỗ | 2070 | 2120 | 2170 |
|---|---:|---:|---:|
| Độ cao | 993 m | 1000 m | 1009,2 m |

Nếu độ cao gọi lên nằm giữa 993 và 1009,2 thì chỗ ấy nằm giữa 2070 và 2170. Vì sao? Nếu giáo sư ở 2070 hoặc xa hơn về bên trái thì độ cao chỉ đến 993 là cùng, vì đường lúc nào cũng đi lên. Phía bên phải cũng thế. Vậy giáo sư đọc sai chưa đến 7 mét thì bác Imsoll vẫn tìm thấy ông trong vòng 50 mét. Với sai số khác, ta lấy hai chỗ kề bên khác, và lúc nào độ cao ở đó cũng một bên thấp hơn, một bên cao hơn. Vậy cuộc cá cược nào cũng đáp được, và $h^{-1}$ liên tục.

![Hình 4. Cuộc cá cược ở chiều ngược lại. Quãng cho phép trên mặt đất cho hai độ cao, và mọi độ cao nằm giữa hai độ cao ấy đều dẫn về quãng này.](figs/04-vi.svg)

## Nơi từng có cây cầu

Hãy đọc lại lý lẽ vừa rồi và tìm xem ta dùng việc *con đường* không nhảy bậc ở chỗ nào. Không chỗ nào cả. Ta chỉ dùng hai điều: đường lúc nào cũng đi lên, và lùi hay tiến 50 mét thì vẫn *còn* đường.

Nếu thiếu mất một khúc thì sao? Sau lều có một con đường thứ hai. Trong kilômét đầu tiên, đường lên đều đặn từ 900 mét đến 1000 mét. Tiếp theo từng có một cây cầu treo bắc ngang hẻm núi, phẳng lì, dài một kilômét. Sau cầu, đường đi tiếp từ 1000 mét lên 1100. Mùa xuân vừa rồi, nước lũ cuốn cây cầu đi, kéo theo cả cây cọc đầu cầu, nên điểm ở kilômét 1 cũng không còn. Phần còn lại lúc nào cũng đi lên và không nhảy bậc. Mỗi độ cao từ 900 đến 1100 gặp đúng một lần. Nhìn vào danh sách độ cao thì không thấy thiếu gì cả.

Thế nhưng ai gọi "999,9 mét" thì đang ở kilômét 0,999, phía bên này hẻm núi. Ai gọi "1000 mét" thì đang ở kilômét 2, phía bên kia. Mười xentimét độ cao làm chỗ đứng cách nhau một kilômét, và ở giữa không có lối nào cho một người bưng nồi súp.

![Hình 5. Bên trái: con đường mất cầu có một khoảng trống trên mặt đất. Bên phải: hàm ngược nhảy bậc ở độ cao 1000.](figs/05-vi.svg)

Như vậy chiều đi hỏng thì chiều về cũng hỏng, nhưng hỏng theo kiểu khác:

| Con đường | Chiều ngược lại |
|---|---|
| Nhảy qua một số độ cao | Có khoảng trống: những độ cao ấy không ứng với chỗ nào |
| Có khoảng trống trên mặt đất | Nhảy qua khoảng trống |
| Có một quãng bằng phẳng | Không tồn tại: một độ cao ứng với nhiều chỗ |

Nếu con đường liền một mạch, không nhảy bậc và lúc nào cũng đi lên thì cả ba kiểu hỏng đều bị loại, và hàm ngược cũng có đủ ba tính chất ấy.

## Căn bậc n, và các dụng cụ đo

Với $x$ từ 0 trở lên, $x^3$ liên tục và đồng biến. Hàm số này bắt đầu từ 0 và vượt qua mọi số bạn nêu ra. Vậy theo truyện 6.1, mỗi giá trị $y\ge0$ đều đạt được, và chỉ một lần. Chỗ đạt được ấy là **căn bậc ba** $\sqrt[3]y$. Vậy căn bậc ba của 10 có thật, dù không phân số nào trúng được (khoảng 2,154), và nếu số 10 xê dịch một chút thì căn cũng chỉ xê dịch một chút. Với mọi $x^n$ cũng thế, vậy là được tất cả các căn cùng một lúc. Nếu $n$ lẻ thì giữ lại cả những $x$ âm cũng được, và $\sqrt[3]{-8}=-2$.

Cách này dùng được cả khi hàm ngược chưa có ký hiệu. $f(x)=x^3+x$ lúc nào cũng đi lên, vì cả hai số hạng đều đi lên. Vậy phương trình $x^3+x=y$ có đúng một nghiệm với mỗi $y$. Với $y=2$ thì nghiệm là 1, với $y=10$ thì là 2, với $y=5$ thì khoảng 1,516. Hàm ngược vẫn có đó, dù chưa ai đặt tên.

Còn chiếc cao kế? Cao kế đâu có đo độ cao. Cao kế đo xem không khí đè mạnh đến đâu. Càng lên cao, không khí đè càng nhẹ, lúc nào cũng nhẹ đi và không nhảy bậc, nhờ thế người thợ mới ghi được độ cao lên mặt số. Người thợ cần đúng những gì ta đã cần: chỉ lên hoặc chỉ xuống, không có quãng nào đứng yên. (Áp suất còn thay đổi theo thời tiết. Vì thế phải chỉnh lại cao kế ở một chỗ đã biết độ cao, chẳng hạn bên một tấm biển đồng.)

## Con đường đã đi

![Hình 6. Khi nào một bảng đọc ngược được. Ô cuối cùng là trường hợp hẻm núi.](figs/06-vi.svg)

Alice viết lên mặt sau tờ giấy gói bơ:

::: {.verse}
**Đường về**

| Đứng đâu, cao kế đọc ra,
| Đọc xong, muốn biết đâu là chỗ tôi?
| Khúc nào chỉ dốc lên thôi
| Thì ghi mỗi độ một nơi, chẳng nhầm.
| Gập tờ giấy lại, âm thầm
| Khúc nghiêng thành thoải, khúc nằm dựng lên.
| Cầu trôi thì chớ đi thêm,
| Kẻo rơi nồi súp, bắt đền ai đây?
:::

Chiều tối, sương lắng xuống thung lũng, và lại nghe thấy tiếng sông. Giờ ta đã biết khá nhiều về một hàm số liên tục trên một đoạn: không bỏ sót giá trị nào, có chỗ cao nhất, một sợi dây dùng được cho mọi chỗ, và có khi đọc ngược được. Nhưng tất cả đều chỉ nói về *chỗ nào*. Dưới kia, dòng sông đang chảy. "Ngay lúc này nước chảy nhanh bao nhiêu?" Oliver hỏi. "Ngay lúc này" không kéo dài chút nào, mà trong khoảng thời gian bằng không thì nước chẳng đi được mét nào. Nhưng trước hết còn phòng thí nghiệm của chương. Xong rồi ta mới xuống sông.

## Bí mật toán học

> **Hàm ngược.** Nếu $f$ không nhận giá trị nào hai lần trên tập xác định $D$ thì $f^{-1}(v)=x$ nghĩa là $f(x)=v$. Tập xác định của $f^{-1}$ là tập mọi giá trị của $f$.
>
> **Không giá trị nào hai lần.** Cho $f$ liên tục trên một khoảng. Khi đó $f$ không nhận giá trị nào hai lần khi và chỉ khi $f$ đồng biến hoặc nghịch biến.
>
> **Hàm ngược liên tục.** Nếu $f$ liên tục và đồng biến trên một khoảng $I$ thì các giá trị của $f$ lập thành một khoảng $J$, và $f^{-1}$ liên tục, đồng biến trên $J$. Với "nghịch biến" cũng đúng như thế.
>
> **Căn bậc $n$.** Với mỗi $n\ge1$ và mỗi $y\ge0$ có đúng một $x\ge0$ sao cho $x^n=y$, và $\sqrt[n]y$ liên tục theo $y$.

Cách đọc các ký hiệu: số $-1$ trong $f^{-1}$ không phải là số mũ. $f^{-1}(v)$ là một chỗ, còn $\frac1{f(v)}$ là 1 chia cho một số. $\sqrt[n]y$ đọc là "căn bậc $n$ của $y$". Chữ "khoảng" trong khung trên dùng theo nghĩa rộng: có thể kể cả đầu mút, có thể không, cũng có thể kéo dài mãi. Hàm số không nhận giá trị nào hai lần còn gọi là **đơn ánh**.

Chứng minh của ý thứ ba, cho một chỗ $c$ nằm bên trong $I$: đặt $v=f(c)$, và lấy $\varepsilon>0$ đủ nhỏ để $c-\varepsilon$ và $c+\varepsilon$ đều thuộc $I$. Khi đó $f(c-\varepsilon)<v<f(c+\varepsilon)$. Chọn $\delta$ là khoảng cách nhỏ hơn trong hai khoảng cách từ $v$ đến hai giá trị ấy. Giá trị nào cách $v$ chưa đến $\delta$ thì chỗ của nó nằm giữa $c-\varepsilon$ và $c+\varepsilon$. Nếu $c$ là một đầu mút thì chỉ cần xét một phía.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm ngược | Bảng đọc từ phải sang trái | Từ độ cao tìm về chỗ |
| Không giá trị nào hai lần | Ba chỗ cho một nồi súp | Xem có đường về hay không |
| Cắt bớt tập xác định | Chỉ được gọi từ phía trên chỗ trũng | Tạo ra hàm ngược, như với $\sqrt x$ |
| Ảnh trong gương | Giấy gói bơ, gập theo $y=x$ | Vẽ hàm ngược, thấy dốc và thoải đổi vai |
| Hàm ngược liên tục | Hai chỗ kề bên, một thấp hơn, một cao hơn | Sai ít về độ cao thì sai ít về chỗ |
| Khoảng trống và nhảy bậc | Con sông cuốn mất cây cầu | Hỏi trước xem đường có liền một mạch không |

## Thử nghĩ xem

1. Có người che hết mặt đồng hồ, chỉ để lộ kim giờ. Bạn có đọc được giờ không? Còn nếu chỉ lộ kim phút?
2. Nếu chỉ giữ lại những $x$ không vượt quá 0 thì hàm ngược của $x^2$ là hàm số nào?
3. Một hàm số trên đoạn từ 0 đến 1 đồng biến nhưng nhảy bậc tại $\frac12$. Hàm số ấy có hàm ngược không? Hàm ngược ấy có gì lạ?

::: {.answers}
**Lời giải.** 1. Với kim giờ thì được, nếu biết đang là buổi sáng hay buổi chiều. Trong mười hai giờ, kim quay đúng một vòng và chỉ đi tới, nên mỗi vị trí gặp một lần. Kim phút thì trong mười hai giờ trở lại cùng một vị trí mười hai lần. Kim phút cho biết phút và im lặng về giờ. 2. Đó là $-\sqrt x$. Bây giờ giá trị 4 ứng với $-2$, và đồ thị là nửa kia của ảnh trong gương. 3. Có, vì không giá trị nào gặp hai lần. Nhưng những số bị nhảy qua không ứng với chỗ nào, nên tập xác định của hàm ngược có một khoảng trống. Ở những nơi có giá trị, hàm ngược liên tục, vì trong lý lẽ của ta không hề dùng đến việc con đường không nhảy bậc.
:::

## Ghi chú lịch sử

**Ký hiệu có số 1 bé xíu.** Năm 1813, trong một bài báo in ở Luân Đôn, John Herschel viết $\cos^{-1}$ để chỉ hàm ngược của cosin, kèm một chú thích dài cả trang để giải thích vì sao. Ý tưởng ấy hay: nếu làm một việc hai lần thì ghi số 2 nhỏ, vậy gỡ việc ấy ra thì đáng được ghi số $-1$ nhỏ. Một người Đức tên là Burmann đã nghĩ ra trước ông. Ở lục địa châu Âu, người ta chuộng tên $\arccos$ hơn. Ngày nay hai cách viết vẫn sống cạnh nhau, và trên nhiều máy tính bỏ túi, phím bấm ghi $\cos^{-1}$. Vì thế năm nào cũng có học sinh tưởng đó là "1 chia cho cosin", như Oliver với con đường.

*Nguồn: "Earliest Uses of Symbols for Trigonometric and Hyperbolic Functions", MacTutor, dẫn theo F. Cajori, "A History of Mathematical Notations", tập 2.*

**Độ cao trong hơi nước.** Trên núi, nước sôi sớm hơn ở bờ biển, vì không khí đè lên mặt nước nhẹ hơn. "Hints to Travellers", cuốn sách của Hội Địa lý Hoàng gia Anh dành cho những người đi xa, năm 1921 có tả một loại nhiệt kế dùng vào việc này. Nhiệt kế đặt trong hơi của nước đang sôi, và vì hầu như chỉ dùng để tìm độ cao nên thường được gọi là hypsometer, theo một từ Hy Lạp nghĩa là độ cao. Người đi đường đọc nhiệt độ, tra bảng để biết áp suất, rồi từ áp suất tìm ra độ cao. Thế là đọc ngược hai cái bảng, vì trên núi độ cao quyết định áp suất, rồi áp suất quyết định nhiệt độ sôi. Cuốn sách khuyên dùng nhiệt kế chia vạch đến từng một phần năm mươi độ. Phải kỹ như thế, vì một độ ứng với chừng 300 mét độ cao.

*Nguồn: E. A. Reeves (chủ biên), "Hints to Travellers, Scientific and General", tập 2, Royal Geographical Society, bản in lần thứ 10, năm 1921.*
