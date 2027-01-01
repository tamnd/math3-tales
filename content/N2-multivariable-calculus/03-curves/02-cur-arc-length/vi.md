---
title: Sợi dây trên những cái đinh
form: 2
quote: "Bảy mét rưỡi thì ai dùng cũng đủ."
by: "Oliver, lần đầu đến cửa hàng"
---

Trên bánh xe bên trái có một cái đinh nhô ra, ngay ở vành, và cái đinh ấy biết vẽ lên tường. Bác Barsev, người dắt la mà bước nào cũng bắt đầu từ chỗ mình đang đứng, biết chuyện này từ nhiều năm nay và chẳng để tâm. Nhưng hôm nay chiếc xe lăn qua dãy chuồng dài vừa quét vôi trắng, và khi xe đi khỏi thì trên tường còn lại một hình vòm màu xám, đẹp như cửa nhà thờ lớn.

Perhaps, con la của bác, ngoái lại nhìn một lần rồi đi tiếp. Bác Barsev nhìn lâu hơn. Bác bảo cái vòm này phải giữ lại, phải đóng một sợi dây màu cam dọc theo nét vẽ, từ chân này sang chân kia. "Thế thì phải mua bao nhiêu dây?"

Bánh xe có bán kính đúng một mét. Vậy sau một vòng nó lăn được $2\pi\approx6{,}28$ mét trên mặt đất, và hai chân vòm cách nhau chừng ấy. Đỉnh vòm cao hai mét. Oliver muốn về trước bữa trưa nên đóng ba cái đinh, mỗi chân một cái, trên đỉnh một cái, rồi kéo một sợi chỉ thật căng từ đinh này sang đinh kia.

![Hình 1. Cái đinh trên bánh xe vẽ nên hình vòm. Với ba cái đinh, hai ở chân và một ở đỉnh, sợi chỉ thẳng rời khỏi nét vẽ hai lần.](figs/01-vi.svg)

Mỗi nửa đi ngang $\pi$ mét và đi lên $2$ mét, nên dài $\sqrt{\pi^2+2^2}\approx3{,}72$ mét. Cả hai nửa là $7{,}45$ mét. Oliver mua về, đóng dây vào ba cái đinh. Ở hai bên đỉnh, sợi dây thẳng đuột. Nét vẽ bên cạnh thì không.

## Oliver đi mua dây

Thế là cậu đóng thêm hai cái đinh, mỗi bên một cái, ở chỗ bánh xe quay được một phần tư vòng và ba phần tư vòng. Bây giờ dây phải đi qua cả hai chỗ ấy, và dây bị thiếu. Cậu quay lại cửa hàng.

Vì sao dây nhất định phải thiếu? Giữa hai cái đinh, sợi dây đi thẳng. Đóng thêm một cái đinh thứ ba vào giữa, lệch sang bên một chút, thì dây phải đi vòng qua đó. Mà đi vòng thì không bao giờ ngắn hơn đi thẳng. Đó là bất đẳng thức tam giác ở Chương 1. Cho nên mỗi cái đinh mới chỉ có thể đòi thêm dây, không bao giờ trả lại dây.

| Số đoạn thẳng | Số mét dây | Thêm so với trước |
|---:|---:|---:|
| 1 | 6,283 | |
| 2 | 7,448 | 1,165 |
| 4 | 7,820 | 0,371 |
| 8 | 7,951 | 0,131 |
| 16 | 7,987 | 0,037 |
| 32 | 7,997 | 0,010 |

Các cái đinh đứng ở những phần bằng nhau của vòng quay. Các số trong bảng đều được tính bằng định lý Pythagoras, như cách vừa tính dòng thứ hai.

![Hình 2. Vẫn hình vòm ấy với 1, 2, 4 và 8 đoạn thẳng. Khe hở giữa dây và nét vẽ hẹp lại rất nhanh.](figs/02-vi.svg)

Đến lần thứ tư, ông chủ cửa hàng hỏi Oliver có muốn ngồi nghỉ một lát không. Oliver nói cậu không hiểu. Lần nào dây cũng dài thêm. Tại sao cậu không phải mua hết cả cửa hàng?

Hãy nhìn cột cuối. Mỗi lần thêm đều ít hơn lần trước, chẳng mấy chốc chỉ còn khoảng một phần tư. Giáo sư Abel, vừa đến xem bức tường, hỏi bao nhiêu mét thì đủ cho mọi sợi dây mà Oliver có thể đóng được. Mười, Oliver đáp. Chín có đủ không? Tám rưỡi thì sao? Hai thầy trò cứ thế hạ dần, và hình như đến 8 thì phải dừng. Có 8 mét thì sợi dây nào trong bảng cũng làm được. Có 7,99 mét thì sợi cuối cùng không làm được.

Từ đó từ "dài" có nghĩa rõ ràng. **Độ dài** của một con đường cong là số nhỏ nhất mà không sợi dây nào, kéo thẳng từ chỗ này sang chỗ kia dọc theo con đường, vượt qua được. Dây thì thẳng, thước nào cũng đo được. Con đường thì không thẳng, và nó nhận độ dài của mình từ những sợi dây.

::: {.verse}
**Sợi dây**

| Oliver vác dây về,
|     Đóng thêm đinh nữa lại chê ngắn rồi.
| Mua thêm cho đủ dây thôi,
|     Đóng thêm đinh nữa lại ngồi thở ra.
|
| Chủ hàng hỏi nhỏ: "Bao xa?"
|     Thầy cười: "Tám mét chắc là đủ dây.
| Bao nhiêu đinh nữa vào đây,
|     Dây căng đến mấy chẳng đầy tám đâu."
:::

## Cũng con số ấy, tính từ tốc độ

Đến lúc này mới chỉ là hình như bằng 8. Để cho chắc, Alice không hỏi bức tường nữa mà hỏi cái đinh. Cái đinh đi nhanh bao nhiêu?

Cho thời gian $t$ là góc mà bánh xe đã quay, như vậy cả vòng là $t=2\pi$. Khi vòng quay bắt đầu, đinh ở dưới cùng. Vị trí của đinh là $(t-\sin t;\ 1-\cos t)$: trục bánh xe đã lăn đi một đoạn $t$ và cao một mét, còn cái đinh thì đi quanh trục. Theo bài trước, mỗi tọa độ của vận tốc là một đạo hàm. Vận tốc là $(1-\cos t;\ \sin t)$.

| Bánh xe quay | chưa quay | 1/4 vòng | 1/2 vòng | 3/4 vòng | cả vòng |
|---|---:|---:|---:|---:|---:|
| Vận tốc | $(0;0)$ | $(1;1)$ | $(2;0)$ | $(1;-1)$ | $(0;0)$ |
| Tốc độ | 0 | 1,41 | 2 | 1,41 | 0 |

Cái đinh trên bánh xe đang lăn đứng yên đúng lúc chạm đất, và ở trên đỉnh thì đi nhanh gấp đôi chiếc xe. Độ dài của vận tốc là $\sqrt{(1-\cos t)^2+\sin^2t}=\sqrt{2-2\cos t}$, và cũng chính là $2\sin\frac t2$, theo công thức góc nhân đôi ở N1.

Tốc độ thì liên quan gì đến độ dài? Trong một khoảng thời gian ngắn $\Delta t$, cái đinh đi được khoảng tốc độ nhân với $\Delta t$. Đó là diện tích của một tấm ván mỏng, cao bằng tốc độ và rộng bằng $\Delta t$. Xếp mọi tấm ván cạnh nhau thì được diện tích dưới đường cong tốc độ, tức là một tích phân, như ở N1 Chương 10. Ở đây tính được chính xác:

$$\int_0^{2\pi}2\sin\frac t2\,dt=\Bigl[-4\cos\frac t2\Bigr]_0^{2\pi}=4+4=8.$$

![Hình 3. Tốc độ của cái đinh trong một vòng, với những tấm ván bên dưới. Mỗi tấm rộng Δt và cao bằng tốc độ. Cả diện tích dưới đường cong là 8.](figs/03-vi.svg)

Đúng tám mét, bằng bốn lần chiều cao bánh xe. Đường cong do một đường tròn vẽ ra, thế mà chẳng thấy $\pi$ ở đâu.

## Vì sao hai con số bằng nhau

Các sợi dây cho biết độ dài nghĩa là gì. Tốc độ cho biết phải tính thế nào. Cần có ai kiểm tra rằng cả hai cùng nói về một con số, và việc ấy gồm hai nửa.

**Không sợi dây nào dài hơn tích phân.** Lấy một đoạn dây thẳng, từ đinh này sang đinh kia. Cái đinh trên bánh xe cũng đi từ chỗ này sang chỗ kia, bằng rất nhiều bước nhỏ. Nối mọi bước nhỏ ấy lại thì cũng đến đúng nơi mà đoạn thẳng đến, chỉ là có gấp khúc. Vì thế đoạn thẳng dài nhất cũng chỉ bằng tất cả các bước nhỏ cộng lại, mà đó chính là thứ tích phân cộng.

**Dây khéo thì sát đến đâu cũng được.** Bây giờ hãy chia thời gian thành những khoảng ngắn đến mức trong mỗi khoảng, vận tốc thay đổi không quá một số rất nhỏ $\varepsilon$. Có thể chọn một độ ngắn dùng được cho cả con đường cùng lúc, đó là tính liên tục đều ở Chương 2. Trong mỗi khoảng như vậy, cái đinh đi gần như thẳng. Vì thế đoạn dây thẳng hụt nhiều nhất khoảng $2\varepsilon$ trên mỗi đơn vị thời gian, một phần do vận tốc thay đổi, một phần do tốc độ thay đổi. Cả vòng, dây hụt nhiều nhất $2\varepsilon\cdot2\pi$. Bạn chọn $\varepsilon$ nhỏ bao nhiêu thì phần hụt cũng nhỏ theo bấy nhiêu.

![Hình 4. Ba mẩu của cùng một con đường, trong thời gian ngắn dần. Mẩu càng ngắn, các mũi tên càng ít xoay, và sợi dây thẳng càng ít bị hụt.](figs/04-vi.svg)

Ta đã dùng hai điều kiện: có vận tốc, và vận tốc không có bước nhảy, kể cả ở hai đầu. Nếu con đường có vài góc gãy, ta đo từng mẩu giữa các góc rồi cộng lại.

## Những ngọn đồi là đồ thị

Nếu con đường là đồ thị của một hàm số $f$, ta đi về đông với tốc độ $1$ và đi lên với tốc độ $f'(x)$. Vì thế dưới dấu tích phân là $\sqrt{1+f'(x)^2}$. Sau chuồng la, bác Barsev có một con dốc như vậy, cao $\frac23x^{3/2}$ ở khoảng cách $x$, từ $0$ đến $3$ mét. Độ dốc của nó là $\sqrt x$, nên độ dài là tích phân của $\sqrt{1+x}$:

$$\int_0^3\sqrt{1+x}\,dx=\tfrac23\bigl(4^{3/2}-1\bigr)=\tfrac{14}3\approx4{,}67.$$

Sợi chỉ kéo thẳng từ chân dốc lên đỉnh dốc dài $\sqrt{3^2+(2\sqrt3)^2}=\sqrt{21}\approx4{,}58$ mét. Nó ngắn hơn, đúng như phải thế, nhưng không ngắn hơn nhiều.

Đừng quen với sự may mắn này. Dưới dấu căn thường là một biểu thức mà người ta không viết nổi nguyên hàm bằng những hàm số đã biết. Đường đua hình bầu dục $(2\cos t;\ \sin t)$ là như vậy, và một vòng của nó dài khoảng $9{,}69$. Con số ấy do máy cộng những tấm ván mỏng mà ra.

## Con đường không cửa hàng nào đủ dây

"Vậy con đường nào cũng có độ dài," Oliver nói. Cậu đã bắt đầu thấy mến số 8. Giáo sư vẽ một thứ gì đó vào giữa hai thanh gỗ chụm đầu, và không nói một lời.

![Hình 5. Con đường t·sin(1/t) lên xuống giữa hai đường thẳng. Hình được kéo ngang ra nhiều lần. Gần số 0, hình vẽ không đủ chỗ cho tất cả các đỉnh của nó.](figs/05-vi.svg)

Đó là đồ thị của $t\sin\frac1t$ với $t$ từ $0$ đến $1$, và có giá trị $0$ tại $0$. Nó không có bước nhảy, cả hình nằm gọn trên một tờ giấy. Nó chạm vào hai thanh gỗ hết lần này đến lần khác. Lần chạm thứ $k$ ở chỗ $t=\frac2{(2k+1)\pi}$, và ở đó con đường cách đường giữa đúng bằng chừng ấy. Đi từ đường giữa ra thanh gỗ rồi quay về, con đường phải dài hơn hai lần độ cao này. Vì thế cả con đường dài hơn tổng của mọi độ cao. Mà các độ cao ấy giống như $\frac13+\frac15+\frac17+\dots$, tổng mà N1 Chương 4 đã cho thấy là vượt qua mọi số.

| Tổng các độ cao vượt quá | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| sau bấy nhiêu lần chạm | 23 | 555 | 12 852 | 297 408 |

Tổng lớn lên rất chậm, nhưng không dừng lại. Ai nêu ra một số nào thì dọc theo hình vẽ bé nhỏ này cũng có một sợi dây dài hơn số ấy. Con đường như vậy không có độ dài. Khi $t$ về $0$, vận tốc của nó không có giới hạn, nên điều kiện ở mục trước bị hỏng, chỉ ở đúng một đầu này thôi.

## Con đường đã đi

![Hình 6. Dây thẳng cho biết ý nghĩa, tốc độ cho biết cách tính.](figs/06-vi.svg)

Đến trưa, sợi dây màu cam đã nằm trên tường, tám mét cả thảy, với nhiều đinh đến mức bức tường trông như có một dải lông nhím. Bác Barsev đi chậm rãi dọc theo sợi dây và muốn biết sau đúng một mét thì mình ở đâu. Rồi sau hai mét. Có thể đặt cột cây số lên một con đường không mang theo giờ giấc nào không?

## Bí mật toán học

> Cho đường cong $\boldsymbol\gamma:[a;b]\to\mathbb R^n$. Với các thời điểm $a=t_0<t_1<\dots<t_m=b$, sợi dây đi qua các vị trí tương ứng dài
>
> $$\sum_{k=1}^m\lVert\boldsymbol\gamma(t_k)-\boldsymbol\gamma(t_{k-1})\rVert.$$
>
> **Độ dài** $L(\boldsymbol\gamma)$ là số nhỏ nhất không bé hơn bất kỳ tổng nào như vậy, với mọi cách chọn các thời điểm. Nếu không có số nào như thế thì độ dài là vô hạn.
>
> **Định lý.** Nếu vận tốc $\boldsymbol\gamma'$ tồn tại và liên tục trên cả đoạn $[a;b]$ thì độ dài hữu hạn và
>
> $$L(\boldsymbol\gamma)=\int_a^b\lVert\boldsymbol\gamma'(t)\rVert\,dt.$$
>
> **Với đồ thị** $y=f(x)$ trên $[a;b]$ mà $f'$ liên tục, độ dài là $\int_a^b\sqrt{1+f'(x)^2}\,dx$.

Cách đọc các ký hiệu: $t_0$ đến $t_m$ là thời điểm của các cái đinh, và $m$ là số đoạn thẳng. Hai vạch đôi bao quanh hiệu của hai vị trí là khoảng cách thẳng giữa chúng. $\sum$ cộng các khoảng cách ấy lại. Trong tích phân, hai vạch đôi bao quanh vận tốc nên ở đó chúng là tốc độ, và $\lVert\boldsymbol\gamma'(t)\rVert\,dt$ là diện tích của một tấm ván rất mỏng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dây trên đinh | Thêm một đinh là đòi thêm dây | Có những con số chắc chắn không quá lớn |
| Độ dài | Số nhỏ nhất mà không sợi dây nào vượt qua | Nói rõ độ dài của đường cong nghĩa là gì |
| Cộng tốc độ | Những tấm ván mỏng dưới đường cong tốc độ | Tính ra độ dài |
| Liên tục đều | Một độ ngắn cho cả con đường | Yên tâm rằng hai con số là một |
| Đồ thị | Về đông tốc độ 1, đi lên tốc độ $f'$ | Đo một ngọn đồi |
| $t\sin\frac1t$ | Con đường giữa hai thanh gỗ chụm đầu | Nhớ rằng có khi không có độ dài |

## Thử nghĩ xem

1. Một con đường thẳng đi theo $(3t;\ 4t)$ với $t$ từ $0$ đến $2$. Hãy tìm độ dài từ tốc độ, rồi kiểm tra bằng định lý Pythagoras.
2. Oliver nói: "Đóng thêm đinh mà đóng vụng thì dây cũng có thể ngắn đi chứ." Cậu nói có đúng không?
3. Con đường có gai $(t^2;\ t^3)$ với $t$ từ $0$ đến $1$ có tốc độ $t\sqrt{4+9t^2}$. Nó dài bao nhiêu, và sợi chỉ kéo thẳng từ đầu đến cuối dài bao nhiêu?

::: {.answers}
**Lời giải.** 1. Vận tốc là $(3;4)$, nên tốc độ luôn là $5$, và $5\cdot2=10$. Điểm cuối là $(6;8)$, và $\sqrt{36+64}=10$. 2. Không. Nếu đóng thêm một cái đinh mà không nhổ cái nào, dây phải đi qua thêm một chỗ nữa, và đi vòng thì không bao giờ ngắn hơn. Nếu đinh mới nằm sẵn trên sợi dây thẳng thì độ dài giữ nguyên. 3. Một nguyên hàm của $t\sqrt{4+9t^2}$ là $\frac1{27}(4+9t^2)^{3/2}$. Vậy độ dài là $\frac1{27}(13\sqrt{13}-8)\approx1{,}44$. Sợi chỉ dài $\sqrt2\approx1{,}41$.
:::

## Ghi chú lịch sử

**Đem đường cong lên cân.** Hình vòm do cái đinh vẽ ra có tên là đường cycloid. Galileo đặt cái tên ấy năm 1599, và bốn mươi năm sau ông vẫn còn nghĩ về nó. Ông không tính được diện tích bên dưới, nên ông cắt hình ấy bằng kim loại rồi đem cân so với hình tròn sinh ra nó. Tỉ số gần bằng 3 và 1, và ông đoán rằng đó không phải là một phân số. Năm 1634 Roberval chứng minh tỉ số ấy đúng bằng 3. Độ dài của vòm do Christopher Wren tìm ra năm 1658: tám lần bán kính.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Cycloid", MacTutor History of Mathematics Archive.*

**Một sinh viên về đích trước.** Năm 1657 William Neile, lúc ấy còn là sinh viên ở Oxford, tìm được độ dài của đường cong $y^3=ax^2$, đường có một cái gai ở $0$. Ông là người đầu tiên tìm được độ dài của một đường cong thuộc loại này, loại được cho bằng một phương trình giữa các lũy thừa của $x$ và $y$. John Wallis in công trình ấy năm 1659, trong một cuốn sách về đường cycloid. Cũng khoảng thời gian đó, Hendrik van Heuraet ở Hà Lan tự tìm được một phương pháp của riêng mình. Xoay nghiêng đi, đường cong của Neile chính là đường cong trong câu hỏi thứ ba.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Neile", MacTutor History of Mathematics Archive.*
