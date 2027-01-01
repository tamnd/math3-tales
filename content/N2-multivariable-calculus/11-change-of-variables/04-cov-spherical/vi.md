---
title: Con lăn nghiêm nghị
form: 2
quote: "Cấm đẩy, cấm thổi, cấm mèo vào đường đua."
by: "Thể lệ cuộc đua, dán trên cửa căn nhà gỗ"
---

Trên cửa nhà gỗ có dán một tờ thông báo: *Mười giờ đua. Ba mét xuống dốc, trên tấm ván dài. Dự thi: con lăn, quả cầu, cái vòng.* Cả ba cùng một loại gỗ, đường kính bằng nhau. Con lăn đặc ruột, đã nén tuyết ba mươi năm nay. Quả cầu cũng đặc. Cái vòng thì chỉ là một vành gỗ mỏng, ở giữa chẳng có gì ngoài phong cảnh.

Tiền cược nhận ở cửa sổ. Oliver đặt một đồng vào con lăn, vì trông nó nghiêm nghị. Cậu bảo chẳng ai lại đi cược cho một món đồ chơi. Giáo sư Abel đặt một đồng vào quả cầu và không nói vì sao. Alice vẫn để đồng tiền của mình trong túi. Mới chín giờ mười lăm, còn kịp tính. Món nào sẽ về nhất?

## Quay cũng tốn sức

Lăn xuống dốc là làm hai việc: vừa đi tới, vừa quay. Độ cao của tấm ván phải chia cho cả hai việc: phần nào dành cho quay thì không còn để đi tới. Vậy món nào khó quay thì phải thua.

Một vật khó quay tới mức nào, Chương 10 đã đo: lấy từng mẩu nhỏ, nhân khối lượng của nó với bình phương khoảng cách tới trục, rồi cộng lại. Tổng ấy gọi là **mômen quán tính**. Đem chia cho khối lượng cả vật, ta còn lại trung bình của bình phương khoảng cách từ gỗ tới trục. Với cái vòng thì khỏi cần cộng. Gỗ của nó nằm cả ở vành, cách trục $R$, nên trung bình là $R^2$.

![Hình 1. Ba món dự thi nhìn từ phía mặt tròn, trục là dấu chấm. Ở con lăn, một nửa số gỗ nằm trong đường tròn đứt nét. Ở quả cầu, chỗ nào đậm hơn thì phía sau có nhiều gỗ hơn.](figs/01-vi.svg)

Ở con lăn, gỗ có khắp nơi từ trục ra tới vành. Hãy cắt nó bằng tấm lưới của cái bánh, rồi cho mỗi mẩu thêm một bề dày: khoảng cách $r$ tới trục, góc quay $t$ và vị trí $z$ dọc theo trục. Ba con số này gọi là **tọa độ trụ**. Một mẩu sàn có diện tích $r\,dr\,dt$ trở thành một khối cao $dz$, nên thể tích của nó là $r\,dr\,dt\,dz$. Hệ số vẫn là $r$.

![Hình 2. Một khối nhỏ của con lăn, và mặt đáy nhìn từ trên xuống. Ba cạnh là bước ra ngoài, quãng đường dọc theo vòng tròn, và bước dọc theo trục.](figs/02-vi.svg)

Góc quay và vị trí dọc trục không làm khoảng cách thay đổi, nên khi lấy trung bình, chúng tự triệt tiêu. Chỉ còn một tổng theo $r$, trong đó mỗi khoảng cách được tính $r$ lần:

$$\frac{\int_0^Rr^2\cdot r\,dr}{\int_0^Rr\,dr}=\frac{R^4/4}{R^2/2}=\frac12R^2$$

Chỉ bằng một nửa cái vòng. "Tớ đã bảo nó có nhiều đức tính mà," Oliver nói.

## Quả cầu cũng có lưới

Giờ đến quả cầu. Từ lâu người đo băng đã vẽ lên quả cầu của mình những đường tròn, để khi xoay còn biết mình đang ở đâu. Muốn chỉ ra một mẩu gỗ thì cần ba con số. Từ tâm đi ra một khoảng $s$. Từ hướng thẳng lên đỉnh, ngả xuống một góc $w$: ở đỉnh $w=0$, ở bụng quả cầu $w=\frac\pi2$, ở đáy $w=\pi$. Rồi quay quanh trục một góc $t$. Đó là **tọa độ cầu**.

![Hình 3. Một khối nhỏ trong quả cầu, bên cạnh là quả cầu bổ dọc qua trục. Khoảng cách tới trục bằng s nhân sin của w, và cạnh thứ ba của khối là một đoạn của đường tròn có bán kính ấy.](figs/03-vi.svg)

Mỗi khối của lưới này có ba cạnh. Bước ra ngoài là $ds$. Bước xuống dưới đi dọc theo một đường tròn bán kính $s$, nên dài $s\,dw$. Bước thứ ba đi vòng quanh trục, và Oliver ghi ngay là $s\,dt$. Khi đó khối nhỏ có thể tích $s^2\,ds\,dw\,dt$, còn quả cầu có

$$\frac{R^3}3\cdot\pi\cdot2\pi=\frac{2\pi^2}3R^3\approx6{,}58\,R^3$$

Nhưng quả cầu bỏ vừa vào một cái thùng tròn bán kính $R$, cao $2R$, mà cái thùng ấy chỉ chứa được $\pi R^2\cdot2R\approx6{,}28\,R^3$. Chẳng quả cầu nào to hơn cái thùng đựng nó. Có chỗ nào đó đã bị tính quá tay, và mèo Euclid tìm ra đúng chỗ ấy. Nó ngồi trên đỉnh quả cầu, quay theo quả cầu, và cái đuôi của nó chỉ vẽ một vòng tròn bé tí.

Ở gần đỉnh, đường vòng quanh trục rất ngắn. Đó là một đường tròn có bán kính bằng khoảng cách tới trục, $r=s\sin w$. Vậy cạnh thứ ba là $s\sin w\,dt$. Alice lấy những khối nằm cách tâm $10$ xentimét, với bước ra ngoài $1$ xentimét và hai góc đều bằng $\frac1{10}$:

| Góc ngả từ đỉnh | Ra ngoài | Xuống dưới | Vòng quanh trục | Thể tích, cm³ |
|---|---:|---:|---:|---:|
| 5 độ | 1 | 1 | 0,09 | 0,09 |
| 30 độ | 1 | 1 | 0,50 | 0,50 |
| 90 độ | 1 | 1 | 1,00 | 1,00 |

![Hình 4. Ba khối trong bảng, nhìn từ bên ngoài. Chúng cao bằng nhau, nhưng càng gần đỉnh càng hẹp.](figs/04-vi.svg)

Ba cạnh vuông góc với nhau từng đôi một, nên khối nhỏ gần như một cái hộp, và thể tích của nó là tích ba cạnh:

$$dV=s^2\sin w\,ds\,dw\,dt$$

"Gần như" ở đây cũng như hôm lên vách đá: ở xa tâm, chỗ sai chỉ chiếm một phần nhỏ của mỗi khối, và phần nhỏ ấy giảm về $0$. Những khối chạm vào tâm thì khác. Từ $0$ đến $ds$, tích phân cho $\frac{ds^3}3$, còn lấy khoảng cách ở giữa là $\frac{ds}2$ thì chỉ được $\frac{ds^3}4$. Thiếu mất một phần tư, dù $ds$ nhỏ đến mấy. Nhưng gộp cả lại, các khối ấy chỉ là một quả cầu tí hon bán kính $ds$, và thể tích của nó dần về $0$.

Định thức cũng có đúng giá trị ấy. Ba mũi tên của nó vuông góc với nhau từng đôi một và dài $1$, $s$ và $s\sin w$. Có hai nơi cần để ý: ngay trên trục thì góc quay chẳng có nghĩa gì, và góc quay $0$ với góc quay $2\pi$ là một. Nhưng tất cả đều từ mép của cái hộp trên giấy mà ra, và mép thì chẳng nặng gì.

Trên giấy, quả cầu bây giờ là một cái hộp: $s$ từ $0$ đến $R$, $w$ từ $0$ đến $\pi$, $t$ từ $0$ đến $2\pi$. Thể tích của nó là tích của ba tổng ngắn:

$$\begin{gathered}\int_0^R\!s^2\,ds\cdot\int_0^\pi\!\sin w\,dw\cdot\int_0^{2\pi}\!dt\\=\frac{R^3}3\cdot2\cdot2\pi=\frac43\pi R^3\end{gathered}$$

Nhiều người thuộc lòng công thức này từ hồi đi học. Ở đây ta thấy nó từ đâu tới: số $3$ từ các bình phương của $s$, một số $2$ từ góc ngả, và $2\pi$ từ góc quay. Quả cầu bằng $\frac23$ cái thùng.

## Gỗ trong quả cầu

Cho cuộc đua, ta cần trung bình của bình phương khoảng cách tới trục. Alice bắt đầu từ thứ dễ hơn, là bình phương khoảng cách tới tâm. Khoảng cách $s$ được tính $s^2$ lần, nên trung bình là

$$\frac{\int_0^Rs^2\cdot s^2\,ds}{\int_0^Rs^2\,ds}=\frac{R^5/5}{R^3/3}=\frac35R^2$$

Theo định lý Pythagoras, bình phương khoảng cách tới tâm là $x^2+y^2+z^2$. Quả cầu nhìn từ hướng nào cũng như nhau, nên trung bình của $x^2$, của $y^2$ và của $z^2$ phải bằng nhau, mỗi cái là $\frac15R^2$. Nếu trục nằm theo hướng $z$ thì bình phương khoảng cách tới trục chỉ là $x^2+y^2$. Ba phần thì giữ lại hai, tức là $\frac25R^2$.

![Hình 5. Trung bình của bình phương khoảng cách tới tâm gồm ba phần bằng nhau. Chỉ hai phần được tính cho trục.](figs/05-vi.svg)

Gỗ của quả cầu nằm gần trục đến thế là vì nó không chỉ tròn như con lăn mà còn thon lại ở hai đầu. Mười giờ kém năm. Alice lấy đồng tiền trong túi ra.

Độ cao được chia thế nào thì ta tạm tin môn vật lý. Nếu trung bình ấy là $c\cdot R^2$ và vật lăn mà không trượt, thì cứ một phần dành cho đi tới lại có $c$ phần dành cho quay. Vậy chỉ $\frac1{1+c}$ độ cao là làm cho nó chạy nhanh lên. So với một chiếc xe trượt không ma sát, món ấy lăn như thể tấm ván bớt dốc đi: tốc độ của nó chỉ tăng nhanh bằng $\frac1{1+c}$, nên trong cùng một thời gian nó cũng chỉ đi được $\frac1{1+c}$ quãng đường. Ở đây không hề có khối lượng hay bán kính. Vậy khi quả cầu đi hết $3$ mét thì các món kia mới đi được $3\cdot\frac{1{,}4}{1+c}$:

| Dự thi | $c$ | $1+c$ | Đã đi được khi quả cầu tới đích |
|---|---:|---:|---:|
| Quả cầu | 2/5 | 1,4 | 3,00 m |
| Con lăn | 1/2 | 1,5 | 2,80 m |
| Cái vòng | 1 | 2 | 2,10 m |

Đúng mười giờ, người đo băng cắt dây.

::: {.verse}
**Cuộc đua trên tấm ván dài**

| Con lăn đứng đó uy nghi,
| Cậu đem tiền cược, sợ gì, chắc ăn.
| Quả cầu, đồ trẻ con lăn,
| Cái vòng rỗng ruột, ai cần đua chung?
|
| Buông dây, ba món lăn cùng,
| Quả cầu tới trước, mèo vùng dậy mau.
| Con lăn nghiêm nghị theo sau,
| Cái vòng về chót, vì đâu tụt dần?
|
| Gỗ nằm xa trục hay gần
| Mới nên đem tính, kể cân làm gì.
:::

![Hình 6. Tấm ván vào lúc quả cầu tới đích. Con lăn còn cách 20 xentimét, cái vòng còn cách 90.](figs/06-vi.svg)

Oliver đòi đua lại, và lần này cậu lôi trong kho ra con lăn to nhất. Bán kính của nó gấp bốn, khối lượng còn hơn nhiều, và nó thua đúng $20$ xentimét như cũ, đo từ trục tới trục. Con số $c$ có thay đổi đâu. Chỉ một thứ may ra giúp được cậu: các con số trên đúng cho loại gỗ đặc đều khắp nơi. Con lăn gỗ có lõi chì thì nặng ở gần trục, và nó có thể thắng quả cầu. Con lăn bằng chì từ trong ra ngoài thì không, vì $c$ của nó lại là $\frac12$.

Làm ngược lại, từ $c$ ta đoán được bên trong của những nơi không ai tới được. Quả cầu làm bằng một chất duy nhất có $c$ bằng $0{,}4$. Với Trái Đất, người ta ghi $c$ khoảng $0{,}33$. Vậy chất nặng của nó phải nằm sâu bên trong, gần tâm, còn thứ đá ta thấy ở bên trên là phần nhẹ hơn.

## Con đường đã đi

![Hình 7. Hai tấm lưới cho các vật trong không gian, và cách chúng phân thắng bại cuộc đua.](figs/07-vi.svg)

Giáo sư Abel nhận tiền thắng cược, và mãi lúc ấy mới kể vì sao ông biết. Ông có tính gì đâu, ông đã xem cuộc đua này một lần rồi. Alice thì vẫn nhìn $x^2+y^2+z^2$. Trên đường thẳng, bình phương khoảng cách tới điểm giữa chỉ gồm một bình phương. Trong hình tròn nó gồm hai, trong quả cầu gồm ba. Trên giấy, chẳng có gì cấm viết chữ thứ tư, chữ thứ năm. Nhưng ở đó, quả cầu là cái gì, và nó chứa được bao nhiêu?

## Bí mật toán học

> **Tọa độ trụ.** Với $x=r\cos\theta$, $y=r\sin\theta$ và $z$, hệ số là $r$:
>
> $$dV=r\,dr\,d\theta\,dz$$
>
> **Tọa độ cầu.** Với $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$, trong đó $\rho\ge0$, $0\le\varphi\le\pi$ và $0\le\theta\le2\pi$, hệ số là $\rho^2\sin\varphi$:
>
> $$dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$$
>
> Vậy hình cầu bán kính $R$ có thể tích $\frac43\pi R^3$. Với một vật khối lượng $m$, đặc đều khắp nơi, mômen quán tính đối với trục của nó là $\frac12mR^2$ nếu là hình trụ đặc (khối trụ) và $\frac25mR^2$ nếu là hình cầu đặc (khối cầu). Với một vành mỏng thì đó là $mR^2$.

Cách đọc các ký hiệu: $\rho$, chữ Hy Lạp đọc là rô, là khoảng cách tới tâm, trong truyện gọi là $s$. Góc $\varphi$, đọc là phi, là góc ngả từ hướng thẳng đứng, trong truyện là $w$. Còn $\theta$, têta, là góc quay quanh trục, trong truyện là $t$. Khoảng cách tới trục là $r=\rho\sin\varphi$. Ký hiệu $dV$ chỉ một mẩu thể tích nhỏ, $m$ là khối lượng. Có sách đổi chỗ hai chữ $\varphi$ và $\theta$, nên hãy xem hình vẽ của sách trước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khoảng cách, góc quay, chiều cao | Một khối nhỏ của con lăn | Các vật có trục, hệ số $r$ |
| Khoảng cách, góc ngả, góc quay | Quả cầu có vẽ đường tròn | Hình cầu và hình nón, hệ số $s^2\sin w$ |
| Chữ sin | Con mèo trên đỉnh quả cầu | Khối ở gần đỉnh thì hẹp |
| Cái thùng | Quả cầu 6,58 bỏ không vừa | Phát hiện một hệ số sai |
| Ba trung bình bằng nhau | Ba thanh, hai thanh được tính | Tìm ra $\frac25$ mà không cần tích phân khó |
| Con số $c$ | Vạch đích và 20 xentimét | Biết món nào lăn nhanh hơn |

## Thử nghĩ xem

1. Một quả cầu rỗng có toàn bộ gỗ nằm trong lớp vỏ mỏng, cách tâm $R$. Con số $c$ của nó là bao nhiêu, và nó về thứ mấy nếu đua cùng ba món kia?
2. Alice cắt trong quả cầu đặc ra một hình nón có đỉnh ở tâm, gồm mọi góc ngả tới $30$ độ. Cô được mấy phần của quả cầu?
3. Tuyết nằm trong một cái bát: mọi chỗ có $x^2+y^2\le z\le1$. Trong hai tấm lưới, tấm nào hợp, và có bao nhiêu tuyết?

::: {.answers}
**Lời giải.** 1. Trung bình của $x^2+y^2+z^2$ là $R^2$, còn lại hai phần ba, nên $c=\frac23$. Số này nằm giữa $\frac12$ và $1$. Quả cầu rỗng về sau con lăn và trước cái vòng. 2. Chỉ có tổng theo góc ngả thay đổi. Thay vì $2$, nó là $1-\cos30^\circ\approx0{,}134$, nên phần của cô khoảng $0{,}067$, cứ mười lăm phần thì được một. 3. Tấm lưới của con lăn hợp hơn. Ở mỗi chỗ trên sàn, chiều cao đi từ $r^2$ đến $1$, nên thể tích là $2\pi\int_0^1(1-r^2)\,r\,dr=2\pi\,(\frac12-\frac14)=\frac\pi2$. Đó là một nửa cái thùng vừa khít bên ngoài.
:::

## Ghi chú lịch sử

**Quả cầu trên nấm mộ.** Archimedes chứng minh rằng quả cầu có thể tích bằng hai phần ba cái thùng tròn vừa khít bên ngoài nó, và diện tích mặt ngoài cũng bằng hai phần ba, nếu tính cả hai nắp thùng. Ông quý kết quả này tới mức xin cho đặt một hình cầu và một hình trụ trên mộ mình. Năm 75 trước Công nguyên, Cicero ở Sicilia và đi tìm ngôi mộ. Ông thấy một cây cột nhỏ nhô lên khỏi bụi rậm, bên trên có hình của hai vật ấy. Người ta mang liềm tới phát quang lối vào, và khoảng một nửa số dòng thơ khắc bên dưới vẫn còn đọc được. Con số $\frac23$ chính là thương của $\frac43\pi R^3$ và $2\pi R^3$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Archimedes of Syracuse", MacTutor.*

**Đủ chậm để nhìn kịp.** Hòn đá rơi thì quá nhanh với mắt người, còn vật trên dốc thì đi chậm. Từ năm 1602 đến năm 1604, Galileo nghiên cứu mặt phẳng nghiêng và con lắc, và cũng trong thời gian ấy ông tìm ra định luật rơi tự do. Hơn ba mươi năm sau định luật ấy mới được in, trong cuốn Discorsi. Bản thảo được lén đưa ra khỏi nước Ý và xuất bản ở Leiden. Tấm ván trước cửa nhà gỗ cũng nhờ cái chậm ấy mà cho ta thấy được một khoảng chênh $20$ xentimét.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Galileo Galilei", MacTutor; con số của Trái Đất: NASA, "Earth Fact Sheet".*
