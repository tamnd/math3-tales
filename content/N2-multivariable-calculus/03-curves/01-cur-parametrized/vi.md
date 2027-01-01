---
title: Ba giờ thì con la ở đâu?
form: 2
quote: "Tôi không bao giờ trễ. Lúc ấy tôi chỉ đang ở chỗ khác thôi."
by: "Perhaps, theo lời dịch của người dắt la"
---

Chuyện yến mạch thì không được trễ. Có một con la tên là Perhaps, do bác Barsev dắt, ngày nào cũng ăn yến mạch lúc ba giờ chiều, lúc ấy đang ở đâu thì ăn ở đấy. Ba giờ mà chưa có gì ăn là Perhaps ngồi xuống. Một lần Perhaps ngồi xuống giữa cầu, và suốt hai ngày xe thư phải đi vòng dưới thung lũng.

Bác Barsev chở muối và bột từ nhà ga cuối cùng lên các nhà gỗ trên núi, và bác không phải người thích lập kế hoạch. Bác bảo mỗi bước bác đều bắt đầu từ chỗ mình đang đứng. "Ba giờ thì con la ở đâu ạ?" Alice hỏi, vì hôm ấy cô bé được giao mang yến mạch. Bác chỉ tay lên con đường mòn. Nó nằm trên sườn núi như một dải ruy băng ai đánh rơi, có một chỗ tự cắt qua mình.

"Ở trên đường," Oliver nói. Đúng quá, mà biết thế thì cũng chẳng để làm gì.

## Con đường và giờ giấc

Bác Barsev có một thói quen tốt. Cứ đồng hồ nhà ga điểm nửa giờ một lần là bác cúi xuống, lấy phấn ghi giờ lên hòn đá gần nhất. Thế nên chuyến đi hôm qua vẫn còn nằm nguyên trên sườn núi. Ngày nào Perhaps cũng đi đúng đường ấy, vào đúng những giờ ấy. Alice cầm tấm bản đồ kẻ ô, đi từ hòn đá này sang hòn đá kia. Trên bản đồ, điểm $(0;0)$ là một mạch nước. Bên phải là hướng đông, phía trên là hướng bắc, mỗi ô dài một trăm bước chân.

Cô đếm thời gian $t$ bằng giờ, kể từ hai giờ chiều. Như thế 12 giờ rưỡi là $t=-1{,}5$, lúc 1 giờ là $t=-1$, còn lúc 3 giờ là $t=1$.

| Phấn trên đá | 12:30 | 1:00 | 1:30 | 2:00 | 2:30 | 3:00 | 3:30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Thời gian $t$ | −1,5 | −1 | −0,5 | 0 | 0,5 | 1 | 1,5 |
| Về phía đông | 2,25 | 1 | 0,25 | 0 | 0,25 | 1 | 2,25 |
| Về phía bắc | −1,875 | 0 | 0,375 | 0 | −0,375 | 0 | 1,875 |

![Hình 1. Bên trái là con đường không ghi giờ. Bên phải vẫn con đường ấy, có thêm dấu phấn. Một hòn đá mang hai giờ.](figs/01-vi.svg)

Bản đồ bên trái cho biết Perhaps đã đi qua những đâu. Chỉ bản đồ bên phải mới cho biết Perhaps đang ở đâu. Lúc 1 giờ, Perhaps qua một tảng đá cao, vòng quanh bụi cây gai, lúc 2 giờ thì uống nước ở mạch nước, và lúc 3 giờ lại đến đúng tảng đá cao. Vì thế tảng đá ấy có hai dấu phấn, một số 1 và một số 3.

Ở giữa hai dấu phấn, mỗi lúc con la cũng có một chỗ của mình, và Alice tìm được hai quy tắc cho ra cả bảy cột: số phía đông là $t\cdot t$, số phía bắc là $t\cdot t\cdot t-t$. Thử với lúc 2 giờ rưỡi. Phía đông là $0{,}5\cdot0{,}5=0{,}25$, phía bắc là $0{,}125-0{,}5=-0{,}375$. Hai hàm số bình thường chạy theo cùng một chiếc đồng hồ, viết cạnh nhau, là đủ cho một con đường mà không đồ thị đơn lẻ nào vẽ nổi. Ở chỗ $x=0{,}25$ trên trục đông, con đường này đi qua đến hai lần.

Một quy tắc cho mỗi thời điểm một vị trí, không có bước nhảy, được gọi là **đường cong tham số hóa**. Thời gian là tham số. Tất cả những chỗ đường cong đi qua, gộp lại và bỏ hết giờ giấc, là **vết** của nó.

Lúc 1 giờ, khi Perhaps đi ngang, Oliver đang ngồi cạnh tảng đá cao, yến mạch đựng trong chiếc mũ rơm. Cậu không đứng dậy. Alice gọi với theo rằng con la đi mất rồi kìa. Cậu bảo đi đâu thì cứ đi, ba giờ sẽ quay lại đây, trên đá viết thế. Hôm trước cậu đoán mà không nhìn, hôm nay thì cậu đã nhìn. Và cậu đúng.

::: {.verse}
**Oliver ngồi đợi**

| Con la qua lúc một giờ,
|     Oliver vẫn ngồi chờ, chẳng đi.
| "Mũ đầy yến mạch, vội chi?
|     Ba giờ quay lại, việc gì phải lo!"
|
| Ba giờ khách đến ăn no,
|     Hết phần yến mạch, nhai cho rách vành.
| Còn đâu chiếc mũ rơm lành,
|     Đoán thì đoán đúng mà đành đầu không.
:::

## Một vết, nhiều chuyến đi

Chỉ nhìn vết thì mất khá nhiều thông tin. Thử nghĩ đến vành của một mặt đồng hồ. Kim phút đi hết một vòng trong một giờ. Một con bọ nhiều tham vọng hơn đi hai vòng trong một giờ, còn một con bọ không ưa đồng hồ thì đi một vòng theo chiều ngược lại. Cả ba để lại cùng một đường tròn. Đó là ba đường cong có chung một vết, và sau mười lăm phút thì chúng ở ba nơi khác nhau.

![Hình 2. Ba chuyến đi quanh một đường tròn, đều bắt đầu từ trên đỉnh. Sau mười lăm phút, mỗi bên đến một chỗ.](figs/02-vi.svg)

Dưới đây là bốn quy tắc sẽ còn gặp nhiều lần. Trong mỗi quy tắc, $t$ là đồng hồ.

| Con đường | Vị trí lúc $t$ | Nhìn thấy gì |
|---|---|---|
| Đi thẳng | $(1+3t;\ 2-4t)$ | Mỗi giờ thêm đúng một bước $(3;-4)$ |
| Quanh cái cọc, bán kính $r$ | $(r\cos t;\ r\sin t)$ | Một vòng mất thời gian $2\pi$ |
| Lên tháp tròn | $(r\cos t;\ r\sin t;\ ct)$ | Vẫn vòng ấy, còn độ cao $c\,t$ tăng theo đồng hồ |
| Đồ thị của $f$ | $(t;\ f(t))$ | Đi đều về phía đông, $f$ cho biết lên bắc bao nhiêu |

Quy tắc thứ ba có ba số, vì nó rời tấm bản đồ mà leo lên cao. Ngoài ra không có gì khác.

## Con la đang quay mặt về đâu?

Lúc 1 giờ và lúc 3 giờ, Perhaps đứng ở cùng một tảng đá. Thế thì có phải cùng một chuyện xảy ra hai lần không? Alice muốn biết ngay sau đó con la sẽ làm gì. Cô lấy vị trí lúc 1 giờ, $(1;0)$, rồi một vị trí muộn hơn một chút. Hiệu của hai vị trí là một mũi tên. Đem chia cho thời gian, mũi tên cho biết trong chuyến ngắn ấy con la đi được mấy ô mỗi giờ.

| Xuất phát lúc 1 giờ, đi trong | Vị trí mới | Thêm về đông | Thêm về bắc | Số ô mỗi giờ |
|---|---|---:|---:|---|
| Nửa giờ | $(0{,}25;\ 0{,}375)$ | −0,75 | 0,375 | $(-1{,}5;\ 0{,}75)$ |
| Một phần mười giờ | $(0{,}81;\ 0{,}171)$ | −0,19 | 0,171 | $(-1{,}9;\ 1{,}71)$ |
| Một phần trăm giờ | $(0{,}9801;\ 0{,}019701)$ | −0,0199 | 0,019701 | $(-1{,}99;\ 1{,}9701)$ |

Chuyến đi càng ngắn, cột cuối càng gần $(-2;2)$. Mũi tên này là **vận tốc** lúc 1 giờ. Độ dài của mũi tên là **tốc độ**: theo Pythagoras, $\sqrt{(-2)^2+2^2}\approx2{,}83$ ô mỗi giờ.

![Hình 3. Những chuyến đi xuất phát lúc 1 giờ, phần đi thêm chia cho thời gian. Hai mũi tên xám của hai chuyến đầu xoay dần về mũi tên cam (−2; 2). Mũi tên của chuyến thứ ba gần như nằm trùng lên mũi tên cam.](figs/03-vi.svg)

Có một lối đi ngắn hơn. Phần đi về đông chẳng dính gì đến phần đi lên bắc. Cho nên mỗi tọa độ có đạo hàm riêng của mình, như ở N1 Chương 7, và vận tốc là cặp hai đạo hàm ấy. Với $t^2$ và $t^3-t$, ta được mũi tên $(2t;\ 3t^2-1)$. Lúc $t=-1$ đó là $(-2;2)$. Lúc $t=1$ đó là $(2;2)$.

![Hình 4. Tảng đá cao ở (1; 0) lúc 1 giờ và lúc 3 giờ. Chỗ thì một, mũi tên thì hai.](figs/04-vi.svg)

Vậy là không có chuyện gì lặp lại cả. Lúc 1 giờ Perhaps hướng về tây bắc, để vòng qua bụi gai. Lúc 3 giờ Perhaps hướng về đông bắc, lên phía các nhà gỗ. Vận tốc thuộc về thời điểm chứ không thuộc về hòn đá, và ai hỏi "mũi tên ở tảng đá cao" thì phải nói rõ là lúc mấy giờ.

## Con la và sợi dây

Hai mũi tên $(a;b)$ và $(c;d)$ vuông góc với nhau khi $ac+bd=0$. Đó là tích vô hướng ở A1 Chương 1. Thỉnh thoảng bác Barsev buộc Perhaps vào một cái cọc bằng sợi dây dài $5$, và khi dây căng thì con la đi theo đường tròn. Giả sử tính từ cái cọc, Perhaps đang ở $(3;4)$. Từ đó có thể đi về phía nào? Chỉ cần nhích ra thêm chút nào theo hướng sợi dây là dây phải dài ra. Vì thế con la đi vuông góc với dây, chẳng hạn theo mũi tên $(-4;3)$, và quả thật $3\cdot(-4)+4\cdot3=0$.

![Hình 5. Dây căng nên khoảng cách đến cọc không đổi, và vận tốc vuông góc với dây.](figs/05-vi.svg)

Điều này đúng với mọi con đường giữ nguyên khoảng cách đến một điểm, kể cả trong không gian, khi con đường chạy trên một mặt cầu. Quy tắc đạo hàm của tích ở N1 cũng dùng được cho tích vô hướng: tốc độ thay đổi của (vị trí · vị trí) bằng hai lần (vị trí · vận tốc). Khoảng cách không đổi thì tốc độ thay đổi này bằng $0$, nên vị trí và vận tốc vuông góc. Ta sẽ còn cần đến điều này cho những mũi tên khác có độ dài không đổi.

## Hôm cánh cổng bị đóng

Từ mạch nước có một bức tường thấp chạy thẳng về phía đông, và cổng của nó nằm cạnh tảng đá cao. Hôm sau có ai đó đóng mất cổng, nên con la phải tìm lối khác. Perhaps đi xuống dọc mặt nam của bức tường, đến đầu tường ở mạch nước thì quay lại, rồi đi lên dọc mặt bắc. Lần này các dấu phấn theo quy tắc $(t^2;\ t^3)$.

| Thời gian $t$ | −1 | −0,5 | 0 | 0,5 | 1 |
|---|---|---|---|---|---|
| Vị trí | $(1;-1)$ | $(0{,}25;\ -0{,}125)$ | $(0;0)$ | $(0{,}25;\ 0{,}125)$ | $(1;1)$ |
| Vận tốc $(2t;3t^2)$ | $(-2;3)$ | $(-1;\ 0{,}75)$ | $(0;0)$ | $(1;\ 0{,}75)$ | $(2;3)$ |

![Hình 6. Con đường hôm cổng đóng, bức tường nằm giữa hai nửa. Các mũi tên ngắn dần, bằng 0 ở mũi nhọn, rồi lại dài ra theo phía kia.](figs/06-vi.svg)

Con đường có một mũi nhọn như gai. Oliver đi tìm lỗi trong quy tắc, một bước nhảy hay một chỗ đứt nào đó, mà không thấy. $t^2$ và $t^3$ là những hàm số ngoan hết mức. Câu trả lời nằm ở dòng thứ ba: lúc 2 giờ vận tốc là $(0;0)$. Con la đã đứng yên, dù chỉ một khoảnh khắc, thì có thể xoay người tại chỗ rồi đi tiếp theo hướng bất kỳ. Vận tốc giảm về $0$ rồi lại tăng lên, không hề có bước nhảy.

Đường cong có vận tốc không bao giờ bằng $0$ được gọi là **chính quy**. Đường cong như vậy không thể tạo ra gai. Vận tốc có phần đông và phần bắc, và ở mỗi thời điểm ít nhất một phần khác $0$. Giả sử đó là phần đông, và nó dương. Vận tốc không có bước nhảy, nên phần đông còn dương trong một lúc (đó là chuyện của Chương 2). Trong lúc ấy con la cứ tiến dần về đông, không lùi lại, nên đường đi là một mẩu của đồ thị bình thường, với một tiếp tuyến bình thường theo hướng mũi tên. Phần ấy âm, hoặc đó là phần bắc, thì cũng vậy, chỉ khác phía.

Quy tắc này chỉ đúng một chiều. Trên đường cong chính quy thì không có gai. Nhưng đứng nghỉ chưa chắc đã để lại gai. Theo quy tắc $(t^3;t^3)$, con la đi trên một con đường thẳng tắp, và lúc $t=0$ thì đứng yên trên đó một khoảnh khắc. Nhìn vết cũng không biết được điều ấy. Nhìn dấu phấn thì biết.

## Con đường đã đi

![Hình 7. Từ quy tắc cho vị trí đến mũi tên. Mũi tên không bao giờ bằng 0 thì không có gai.](figs/07-vi.svg)

::: {.verse}
**Phấn và mũi tên**

| Nhìn đường biết chỗ đi qua,
|     Phấn ghi trên đá mới ra giờ nào.
| Hai lần đến tảng đá cao:
|     Mũi tên hai hướng, hướng vào, hướng đi.
| Dừng chân một thoáng, có khi
|     Con đường gập nhọn, kém gì mũi gai.
:::

Oliver, giờ đã không còn mũ, nhìn dọc cái vòng từ số 1 đến số 3. Rốt cuộc cậu cũng phải đi hết vòng ấy để nhặt lại phần vành còn sót. Một con đường không có lấy một đoạn thẳng thì dài bao nhiêu, khi mọi cây thước trên đời đều thẳng?

## Bí mật toán học

> Một **đường cong tham số hóa** trong $\mathbb R^n$ là một ánh xạ liên tục $\boldsymbol\gamma:[a;b]\to\mathbb R^n$, $\boldsymbol\gamma(t)=(\gamma_1(t);\dots;\gamma_n(t))$. **Vết** của nó là tập hợp mọi điểm của nó.
>
> **Vận tốc và tốc độ.** Nếu mỗi $\gamma_i$ có đạo hàm thì
>
> $$\begin{gathered}\boldsymbol\gamma'(t)=\lim_{h\to0}\frac{\boldsymbol\gamma(t+h)-\boldsymbol\gamma(t)}h\\=(\gamma_1'(t);\dots;\gamma_n'(t))\end{gathered}$$
>
> là vận tốc, và $\lVert\boldsymbol\gamma'(t)\rVert$ là tốc độ.
>
> **Khoảng cách không đổi.** Nếu $\lVert\boldsymbol\gamma(t)\rVert$ không đổi thì $\boldsymbol\gamma(t)\cdot\boldsymbol\gamma'(t)=0$ với mỗi $t$.
>
> **Chính quy.** Một đường cong có vận tốc liên tục là chính quy nếu $\boldsymbol\gamma'(t)\ne\mathbf 0$ với mỗi $t$. Khi đó ở mỗi thời điểm nó có tiếp tuyến đi qua $\boldsymbol\gamma(t)$ theo hướng của **vector tiếp tuyến đơn vị** $\mathbf T(t)=\boldsymbol\gamma'(t)/\lVert\boldsymbol\gamma'(t)\rVert$.

Cách đọc các ký hiệu: $\boldsymbol\gamma$ là chữ cái Hy Lạp gamma, ở đây chỉ cả quy tắc của chuyến đi. $\boldsymbol\gamma(t)$ là một vị trí, tức là một danh sách $n$ số, với $n=2$ trên bản đồ và $n=3$ trong không gian. Dấu phẩy nhỏ trên cao là đạo hàm, mỗi tọa độ một cái. Hai vạch đôi là độ dài của mũi tên, tức là chuẩn ở Chương 1. $\mathbf T$ là vận tốc chia cho độ dài của chính mình, nên chỉ còn cho biết hướng và có độ dài $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường cong tham số hóa | Mỗi thời điểm một dấu phấn | Nói một vật ở đâu, và vào lúc nào |
| Vết | Dải ruy băng không có phấn | Xem hình dạng, quên đồng hồ |
| Vận tốc | Những chuyến ngắn dần, chia cho thời gian | Biết hướng và nhịp đi ở một thời điểm |
| Tốc độ | Độ dài của mũi tên | Biết nhanh bao nhiêu, bất kể hướng nào |
| Dây căng | Mũi tên vuông góc với dây | Dùng việc một độ dài không đổi |
| Đường cong chính quy | Không đứng nghỉ nên không có gai | Yên tâm là có tiếp tuyến |

## Thử nghĩ xem

1. Một con ốc sên bò theo quy tắc $(1+3t;\ 2-4t)$. Tốc độ của ốc sên là bao nhiêu? Khi nào và ở đâu nó đi qua đường thẳng có số phía bắc bằng $0$?
2. Một con bọ đi vòng theo $(\cos 2t;\ \sin 2t)$, con kia theo $(\cos t;\ \sin t)$. Hai con để lại cùng một vết. Chúng khác nhau ở điểm nào?
3. Một con la đi theo $(t^2;\ t^4)$ với $t$ từ $-1$ đến $1$. Con la đi trên đường nào, và làm gì lúc $t=0$?

::: {.answers}
**Lời giải.** 1. Vận tốc lúc nào cũng là $(3;-4)$, nên tốc độ là $\sqrt{9+16}=5$. Số phía bắc bằng $0$ khi $2-4t=0$, tức là lúc $t=\frac12$, và vị trí là $(2{,}5;\ 0)$. 2. Vận tốc của con thứ nhất là $(-2\sin2t;\ 2\cos2t)$, dài $2$, còn tốc độ của con thứ hai là $1$. Con thứ nhất đi hết vòng trong thời gian $\pi$, con thứ hai trong $2\pi$. 3. Số phía bắc là bình phương của số phía đông, nên con la ở trên đường cong $y=x^2$, và chỉ ở nửa bên phải, vì $t^2$ không bao giờ âm. Con la đi xuống đến $(0;0)$, đứng yên một khoảnh khắc, rồi đi ngược lên theo đúng lối cũ.
:::

## Ghi chú lịch sử

**Điểm nằm giữa hai đường đang chạy.** Tháng Mười năm 1666, Isaac Newton viết một tập nhỏ về chuyển động và đường cong. Trong đó đường cong được vẽ bởi một điểm đang chuyển động. Có hai đường thẳng chạy, một đường cho vị trí theo chiều ngang, đường kia cho vị trí theo chiều lên, và điểm là chỗ chúng gặp nhau. Lấy tốc độ đi lên chia cho tốc độ đi ngang, ông được hướng của tiếp tuyến. Nhiều nhà toán học đã đọc tập giấy này, nhưng hồi đó nó không được in. Trong phép tính của Newton, các đại lượng trôi theo thời gian gọi là fluent, tốc độ thay đổi của chúng gọi là fluxion. Như vậy chuyện hai tọa độ dùng chung một chiếc đồng hồ cũng lâu đời như chính phép tính vi phân và tích phân.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of the calculus", MacTutor History of Mathematics Archive.*
