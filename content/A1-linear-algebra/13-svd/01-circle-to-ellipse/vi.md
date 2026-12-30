---
title: Bữa trưa dài ngoẵng
form: 2
quote: "Không nhận làm hình quả trứng và quả lê. Ai cần trứng xin hỏi gà mái, ai cần lê xin hỏi cây lê."
by: "Giấy dán cạnh khe sau của mấy cỗ máy"
---

Cô bé Alice đã cắt sáu mươi mốt hình tròn bằng bìa cứng, giờ chỉ còn thiếu thứ gì đó để làm hỏng chúng.

Về khoản này thì không đâu bằng nhà kho gạch đỏ sau vườn giáo sư Abel. Trong kho có mười hai cỗ máy. Máy nào cũng có một khe phía trước, một khe phía sau và một tấm biển đồng khắc bốn con số. Việc của chúng cũng giống nhau: cho một mũi tên vào khe trước, một mũi tên khác sẽ chui ra ở khe sau. Giáo sư tự tay đóng chúng hồi còn trẻ, đến giờ ông vẫn gọi chúng là "lũ nhỏ", tuy đứa lớn nhất nặng ngang một con bò.

Trong lũ nhỏ có vài đứa rất ngoan. Nếu bảng số trên biển đọc theo hàng hay theo cột đều như nhau thì cỗ máy ấy gọi là **đối xứng**, và máy đối xứng thì có trục. Đó là những phương vuông góc với nhau. Mũi tên nằm đúng một phương như thế thì qua máy có thể dài ra, ngắn lại hay quay ngược đầu, nhưng không lệch sang bên. Nhưng phần lớn các tấm biển trong kho không đối xứng, và phần lớn các cỗ máy làm lệch gần hết những gì chui vào. Vậy chúng có trục không?

## Cho cả hình tròn vào

Alice không muốn đút từng mũi tên một. Trên mỗi hình tròn cô vẽ sẵn một chùm mũi tên từ tâm ra đến mép, mũi nào cũng dài đúng một gang tay, và cô lấy gang tay làm đơn vị. Thế là một miếng bìa chứa cùng lúc mọi mũi tên dài $1$. Miếng bìa chui ra khỏi máy, liếc một cái là biết máy đã làm gì theo mọi hướng.

Tấm biển thì đọc được từ trước khi chạy máy. Cột thứ nhất cho biết mũi tên $(1;0)$ đi đến đâu, cột thứ hai cho biết mũi tên $(0;1)$ đi đến đâu. Mọi mũi tên khác đều pha từ hai mũi tên này, và ở khe sau, chúng cũng được pha theo đúng tỉ lệ ấy, như ở chương 3: cho vào hai bước sang phải với một bước lên trên thì nhận được hai lần kết quả thứ nhất cộng một lần kết quả thứ hai.

![Hình 1. Một hình tròn và bốn cỗ máy trong bảng, vẽ cùng một tỉ lệ. Mũi tên cam là cột thứ nhất của tấm biển, mũi tên xanh là cột thứ hai.](figs/01-vi.svg)

| Biển của máy | Hình tròn biến thành gì |
|---|---|
| $\begin{pmatrix}3&0\\0&1\end{pmatrix}$ | Rộng gấp ba, chiều cao giữ nguyên |
| $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | Dài ra và ngả sang phải |
| $\begin{pmatrix}2&0\\0&2\end{pmatrix}$ | Hình tròn to gấp đôi mỗi chiều |
| $\begin{pmatrix}2&0\\0&0\end{pmatrix}$ | Một đoạn thẳng, không còn bề rộng |

Đến trưa, hình elip nằm la liệt trên sàn, trên bậu cửa sổ, có cái chui cả vào ủng của Alice. **Elip** là hình tròn bị kéo hoặc nén dọc theo một đường, rồi kéo hoặc nén dọc theo đường vuông góc với đường thứ nhất. Có cái béo, có cái gầy. Nhưng không cái nào giống quả trứng, một đầu to một đầu nhỏ, cũng chẳng cái nào giống quả lê. Trên biển khắc số gì mặc lòng, cả mười hai cỗ máy chỉ biết làm ra đúng một kiểu hình ấy.

## Oliver tính toán bữa trưa

Đúng trưa, Oliver đến, mang theo một ổ bánh mì tròn dẹt và hai quả táo. Ổ bánh từ tâm ra mép vừa đúng một gang. Oliver ngắm nghía và thấy hơi ít cho hai cái bụng. Rồi cậu ngắm cỗ máy bên cạnh.

$$A=\begin{pmatrix}3&0\\4&5\end{pmatrix}$$

Cậu biết đọc biển. Mũi tên $(1;0)$ đi đến $(3;4)$, dài $\sqrt{3^2+4^2}=5$. Mũi tên $(0;1)$ đi đến $(0;5)$, cũng dài $5$. Hướng này dài gấp năm, hướng kia cũng dài gấp năm, vậy thì cả ổ bánh sẽ to gấp năm mỗi chiều. Lập luận như thế, Oliver khía hai mũi tên lên vỏ bánh để làm bằng chứng, rồi cho bữa trưa vào máy.

![Hình 2. Ổ bánh trước và sau. Hai mũi tên đã khía đều dài 5, đúng như Oliver nói. Nhưng ổ bánh không tròn.](figs/02-vi.svg)

Ổ bánh chui ra dài đến nỗi gạt đổ cả bình sữa trên bàn. Bề ngang cũng rộng hơn trước, nhưng chẳng được gấp năm, và bánh không còn tròn nữa mà nằm dài trên bàn như một con thuyền. Oliver đo lại hai vết khía. Vết nào cũng dài $5$ gang, đúng như cậu đã hứa. Nhưng ở khoảng giữa hai vết, nơi chẳng ai hứa gì, mép bánh cách tâm tới $6{,}71$ gang. Còn đo theo bề ngang, mép bánh chỉ cách tâm $2{,}24$ gang.

::: {.verse}
**Ổ bánh tròn**

| Bánh tròn, tớ khía hai đường,
| Đường ngang, đường dọc, đo lường cả hai.
| Chui ra, mỗi vạch đều dài
| Vừa năm gang đúng, chẳng sai chút nào.
| Ngờ đâu giữa lúc tự hào,
| Bánh vươn quá vạch, đổ nhào sữa tươi.
| Hai đường tớ thuộc mười mươi,
| Còn bao hướng khác, nhờ người nhắc cho.
:::

Biết hai mũi tên là đủ để biết cỗ máy, nhưng chưa thấy được mũi tên nào ra dài nhất, mũi tên nào ra ngắn nhất. Hai vết khía lúc vào thì vuông góc, lúc ra bị ép lại còn $36{,}9$ độ. Muốn biết ổ bánh dài rộng bao nhiêu thì đừng trông vào một cặp xiêu vẹo như thế.

## Chữ thập vẫn là chữ thập

Alice bèn đi tìm một cặp tốt hơn. Trên một miếng bìa mới, cô vẽ một chữ thập, hai cánh vuông góc với nhau, rồi cứ mỗi lần thử lại xoay thêm một chút.

| Xoay chữ thập | Cánh thứ nhất ra dài | Cánh thứ hai ra dài | Góc giữa hai cánh |
|---:|---:|---:|---:|
| 0° | 5,00 | 5,00 | 36,9° |
| 15° | 5,92 | 3,87 | 40,9° |
| 30° | 6,51 | 2,77 | 56,3° |
| **45°** | **6,71** | **2,24** | **90,0°** |
| 60° | 6,51 | 2,77 | 123,7° |
| 75° | 5,92 | 3,87 | 139,1° |
| 90° | 5,00 | 5,00 | 143,1° |

![Hình 3. Ba chữ thập trong bảng. Chỉ chữ thập ở giữa vào vuông góc mà ra vẫn vuông góc.](figs/03-vi.svg)

Xoay $45$ độ thì chữ thập chui ra vẫn là chữ thập. Đây không phải chuyện may rủi của bốn con số. Hãy so hàng đầu với hàng cuối của bảng. Xoay chữ thập $90$ độ thì ta lại được chính chữ thập cũ, chỉ có một cánh quay đầu về phía ngược lại. Vì thế góc $36{,}9$ độ, quá hẹp, trở thành góc kề bù là $180-36{,}9=143{,}1$ độ, quá rộng. Ở giữa, góc ấy thay đổi dần, không nhảy cóc. Mà đã đi từ quá hẹp sang quá rộng không nhảy cóc thì thế nào cũng phải đi qua góc vuông. Bốn con số chỉ quyết định chỗ gặp góc vuông nằm ở đâu. Với máy $\begin{pmatrix}1&2\\0&1\end{pmatrix}$, chỗ ấy là $67{,}5$ độ.

Đây chính là cặp mũi tên Alice cần. Mọi mũi tên khác trên miếng bìa đều pha từ hai cánh của chữ thập. Máy kéo cánh thứ nhất dài thành $6{,}71$, kéo cánh thứ hai dài thành $2{,}24$, mà hai cánh vẫn vuông góc. Như vậy cả hình tròn được kéo dọc theo một đường, rồi kéo dọc theo đường vuông góc với đường ấy. Hình tạo ra là elip, không thể là quả trứng.

![Hình 4. Chữ thập đặc biệt của cỗ máy. Hai cánh chui ra là nửa chiều dài và nửa chiều rộng của elip.](figs/04-vi.svg)

Hai độ dài ấy gọi là các **giá trị kỳ dị** của cỗ máy, ký hiệu $\sigma_1$ và $\sigma_2$. Chữ $\sigma$ đọc là "xích-ma", số lớn luôn viết trước. Chúng là độ dài nên không bao giờ âm. Hai cánh đi vào, $\mathbf v_1$ và $\mathbf v_2$, là các vector kỳ dị phải. Hai cánh đi ra, sau khi co lại cho dài đúng bằng $1$, là các vector kỳ dị trái $\mathbf u_1$ và $\mathbf u_2$:

$$A\mathbf v_1=\sigma_1\mathbf u_1,\qquad A\mathbf v_2=\sigma_2\mathbf u_2$$

Vậy là cỗ máy không đối xứng vẫn có trục. Có điều máy cần một chữ thập cho khe trước và một chữ thập khác cho khe sau. Máy đối xứng thì hai khe dùng chung một cặp đường thẳng, tuy có khi một cánh ra lại quay ngược đầu.

## Những mũi tên nổi tiếng khác

Oliver vẫn còn một hi vọng. Hồi chương 8, hai bạn đã gặp các vector riêng, tức là những mũi tên đi vào trên đường thẳng nào thì đi ra trên đúng đường thẳng ấy. Hệ số làm mũi tên dài ra hay ngắn lại gọi là trị riêng. Biết đâu đó chính là hai trục của ổ bánh?

Cỗ máy này có hai đường thẳng như thế. Mũi tên $(0;1)$ dài ra gấp $5$. Mũi tên $(1;-2)$ thành $(3;-6)$, dài ra gấp $3$. Nhưng nửa chiều dài ổ bánh là $6{,}71$, lớn hơn cả $5$. Hơn nữa hai vector riêng này cũng không vuông góc với nhau.

![Hình 5. Đường thẳng của các vector riêng và trục của elip là những đường khác nhau.](figs/05-vi.svg)

Hai loại mũi tên ấy trả lời hai câu hỏi khác nhau.

| | Vector riêng | Vector kỳ dị |
|---|---|---|
| Câu hỏi | Mũi tên nào giữ nguyên đường thẳng của mình? | Chữ thập nào vẫn là chữ thập? |
| Con số đi kèm | Trị riêng, ở đây là 5 và 3 | Giá trị kỳ dị, ở đây là 6,71 và 2,24 |
| Có thể âm không? | Có, khi mũi tên quay ngược lại | Không, vì là độ dài |
| Lúc nào cũng có? | Không. Phép quay 90° làm lệch mọi đường thẳng | Có. Phép quay 90° có hai giá trị 1 và 1 |
| Hợp với việc | Lặp đi lặp lại một bước nhiều lần | Làm một bước rồi xem nó kéo mạnh đến đâu |

Với máy đối xứng thì hai bên trùng nhau, chỉ khác dấu: trị riêng $-3$ cho giá trị kỳ dị $3$.

## Không cần xoay gì cả

Xoay chữ thập cho mười hai cỗ máy thì vui, cho một nghìn cỗ máy thì khổ. Giáo sư Abel, nãy giờ chỉ ngồi ăn táo, viết một dòng lên mặt sau một hình elip. Đó là bình phương độ dài của mũi tên đi ra, khi mũi tên đi vào là $(x;y)$:

$$(3x)^2+(4x+5y)^2=25x^2+40xy+25y^2$$

Ở xưởng gốm trong chương 12, hai bạn đã học cách nhìn ra một cái bát trong một dòng như thế: đứng ở điểm $(x;y)$, con số tính được là độ cao của thành bát ngay tại đó. Mỗi cái bát ứng với một ma trận đối xứng. Hai số đứng trước $x^2$ và $y^2$ nằm trên đường chéo chính. Trong bảng, $x$ gặp $y$ hai lần, một lần là $x$ nhân $y$, một lần là $y$ nhân $x$, nên số $40$ chia đôi cho hai góc còn lại:

$$A^{\mathsf T}A=\begin{pmatrix}25&20\\20&25\end{pmatrix}$$

Ở đây $A^{\mathsf T}$, đọc là "A chuyển vị", là bảng $A$ sau khi đổi hàng thành cột. Mỗi số trong bảng mới là tích vô hướng của hai cột trong bảng $A$: nhân từng cặp số cùng vị trí rồi cộng lại. Cột thứ nhất nhân với chính cột ấy cho $3\cdot3+4\cdot4=25$. Cột thứ nhất với cột thứ hai cho $3\cdot0+4\cdot5=20$. Nhân cột nào trước cũng ra như nhau, cho nên bảng mới luôn đối xứng, dù cỗ máy ban đầu thế nào.

![Hình 6. Cách làm trên giấy. Bảng bình phương độ dài là ma trận đối xứng, và trục của nó chính là chữ thập đặc biệt.](figs/06-vi.svg)

Đã đối xứng thì có trục vuông góc, chương 12 đã cho thấy điều đó. Ở đây hai trục là $(1;1)$ và $(-1;1)$, đúng góc $45$ độ lúc nãy. Có thể thử lại ngay: bảng này đưa $(1;1)$ đến $(45;45)$ và đưa $(-1;1)$ đến $(-5;5)$, vậy hai trị riêng là $45$ và $5$.

Hai số ấy thì liên quan gì đến ổ bánh? Rút trục thứ nhất về độ dài $1$, được khoảng $(0{,}707;0{,}707)$, rồi thay vào dòng giáo sư vừa viết. Kết quả là $12{,}5+20+12{,}5=45$. Thì ra trị riêng chính là bình phương độ dài của cánh đi ra. Trục thứ hai cho $12{,}5-20+12{,}5=5$. Chỉ còn việc lấy căn:

$$\sigma_1=\sqrt{45}\approx6{,}71,\qquad\sigma_2=\sqrt5\approx2{,}24$$

Còn vì sao chữ thập này đi ra vẫn vuông? Hai mũi tên vuông góc với nhau khi và chỉ khi tích vô hướng bằng $0$, đó là phép thử ở chương 10. Máy đưa $(1;1)$ đến $(3;9)$, đưa $(-1;1)$ đến $(-3;1)$, mà $3\cdot(-3)+9\cdot1=0$. Bảng số đối xứng biết trước điều này, vì trong đó cất sẵn các tích vô hướng. Muốn có tích vô hướng của hai mũi tên đi ra, hãy lấy mũi tên thứ nhất lúc đi vào là $(1;1)$, nhân với thứ mà bảng làm ra từ mũi tên thứ hai là $(-5;5)$. Kết quả là $-5+5$, cũng bằng $0$.

Máy nào cũng thế cả. Bảng chỉ nhân trục thứ hai với một con số, nên thứ làm ra vẫn nằm trên trục thứ hai và vẫn vuông góc với trục thứ nhất. Tích vô hướng bằng $0$, và hai cánh đi ra vuông góc với nhau.

## Miếng bánh không ai phết bơ được

Cỗ máy cuối cùng, sát cửa ra vào, có biển $\begin{pmatrix}2&0\\0&0\end{pmatrix}$. Oliver gọt mẩu bánh còn lại cho tròn rồi đút vào. Thứ chui ra dài $4$ gang và không có chút bề rộng nào. Đứng đối diện thì trông thấy, đứng ở đầu mút thì không, còn chuyện phết bơ thì đành thôi.

Máy này có hai giá trị kỳ dị là $2$ và $0$. Số $0$ có nghĩa là một cánh của chữ thập bị ép đến mất hẳn, và elip xẹp thành một đoạn thẳng. Với cỗ máy lớn hơn có chín con số, ta cho vào một quả cầu và nhận được một **elipxoit**, tức là quả cầu được kéo dọc theo ba đường vuông góc với nhau. Khi ấy có ba giá trị kỳ dị, và mỗi số $0$ trong đó lấy đi một chiều.

![Hình 7. Khi một giá trị kỳ dị bằng 0, hình tròn xẹp thành đoạn thẳng. Quả cầu có ba chiều nên có ba giá trị kỳ dị.](figs/07-vi.svg)

Ra khỏi nhà kho, những điều này vẫn dùng được. Bản đồ thế giới thì phẳng, Trái Đất thì không, nên bản đồ nào cũng làm các nước méo đi. Quanh một điểm, bản đồ hoạt động như một cỗ máy trong kho: một vòng tròn tí xíu trên mặt đất thành một elip tí xíu trên giấy. Hai giá trị kỳ dị cho biết ở chỗ ấy bản đồ nói sai bao nhiêu, còn hai trục cho biết sai theo hướng nào.

## Con đường đã đi

![Hình 8. Hai cách tìm giá trị kỳ dị: dùng chữ thập trong nhà kho, hoặc viết một dòng trên giấy.](figs/08-vi.svg)

Hai bạn cắt bánh ra từng lát, và lần đầu tiên trong đời phải bắc thang để ăn trưa. Trên túi giấy đựng bánh, Alice ghi lại những gì buổi chiều đã dạy cô:

::: {.verse}
**Máy làm được gì**

| Cho hình tròn qua máy,
| Chẳng trứng, cũng chẳng lê.
| Chỉ ra elip thôi,
| Kéo giãn theo hai bề.
|
| Có một hình chữ thập
| Vào, ra vẫn góc vuông.
| Đo hai cánh là biết
| Sức kéo của mỗi phương.
|
| Nếu một cánh biến mất,
| Hình mỏng đến không ngờ.
| Bánh dài mà không rộng,
| Bơ đành phết trong mơ.
:::

Rồi cô xếp bốn thứ cạnh nhau: chữ thập đi vào, chữ thập đi ra, và hai độ dài. Về cỗ máy, dường như chẳng còn gì phải biết thêm. Nếu ai đó chỉ có bốn thứ này trong tay, liệu họ có đóng lại được cả cỗ máy không?

## Bí mật toán học

> Cho ma trận $A$ có $m$ hàng và $n$ cột. Ma trận $A^{\mathsf T}A$ đối xứng, và mọi trị riêng đều không âm.
>
> **Giá trị kỳ dị:** căn bậc hai của $n$ trị riêng của $A^{\mathsf T}A$, xếp từ lớn đến nhỏ. Nếu $n$ lớn hơn $m$ thì $n-m$ số cuối chắc chắn bằng $0$, và ta bỏ đi. Còn lại $p$ số, trong đó $p$ là số nhỏ hơn trong hai số $m$ và $n$: $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_p\ge0$.
>
> **Vì sao là bình phương độ dài:** $\lVert A\mathbf x\rVert^2=(A\mathbf x)^{\mathsf T}(A\mathbf x)=\mathbf x^{\mathsf T}(A^{\mathsf T}A)\mathbf x$.
>
> **Kéo mạnh nhất và yếu nhất:** trong mọi $\mathbf x$ có $\lVert\mathbf x\rVert=1$, giá trị lớn nhất của $\lVert A\mathbf x\rVert$ là $\sigma_1$. Nếu $m\ge n$, giá trị nhỏ nhất là $\sigma_n$.
>
> **Chữ thập đặc biệt:** nếu $\mathbf v_1,\dots,\mathbf v_n$ là các vector riêng của $A^{\mathsf T}A$, dài $1$, đôi một vuông góc và xếp cùng thứ tự với các giá trị kỳ dị, thì $A\mathbf v_1,\dots,A\mathbf v_n$ cũng đôi một vuông góc, và $\lVert A\mathbf v_i\rVert=\sigma_i$ khi $i\le p$.

Ký hiệu $\lVert\mathbf x\rVert$ là độ dài của mũi tên $\mathbf x$. Nếu số cột nhiều hơn số hàng, thế nào cũng có những hướng bị mất, vì sau khe ra không đủ chỗ cho tất cả. Khi đó lực kéo yếu nhất bằng $0$, dù không giá trị kỳ dị nào bắt buộc phải bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hình tròn bằng bìa | Mọi mũi tên dài 1 trong một miếng bìa | Liếc một cái là thấy cả cỗ máy |
| Elip | Ổ bánh dài ngoẵng | Hình duy nhất mà máy làm ra từ hình tròn |
| Chữ thập đặc biệt | Quá hẹp, vuông, quá rộng | Tìm trục của mọi cỗ máy |
| Giá trị kỳ dị | Nửa chiều dài và nửa chiều rộng ổ bánh | Nói máy kéo mạnh đến đâu |
| $A^{\mathsf T}A$ | Một dòng viết sau lưng hình elip | Tính mà không cần xoay |
| Giá trị kỳ dị bằng 0 | Miếng bánh không phết bơ được | Biết có một hướng bị mất |

## Thử nghĩ xem

1. Máy $\begin{pmatrix}0&2\\1&0\end{pmatrix}$ đổi chỗ hai hướng và kéo giãn một hướng. Máy làm gì hình tròn, và có những giá trị kỳ dị nào?
2. Có một cỗ máy mà mọi mũi tên dài $1$ đi vào đều đi ra dài $3$. Ta biết gì về các giá trị kỳ dị của máy ấy? Chữ thập nào vẫn là chữ thập?
3. Máy $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ biến hình tròn thành một đoạn thẳng. Đoạn ấy dài bao nhiêu và nằm theo hướng nào?

::: {.answers}
**Lời giải.** 1. Mũi tên $(1;0)$ đi đến $(0;1)$, mũi tên $(0;1)$ đi đến $(2;0)$. Hình tròn thành elip có chiều ngang gấp đôi chiều cao, và các giá trị kỳ dị là $2$ và $1$. 2. Cả hai đều bằng $3$. Hình tròn thành hình tròn lớn hơn, nên chữ thập nào cũng vẫn là chữ thập. Hình tròn không có hướng nào dài nhất. 3. Cả hai cột đều là $(1;1)$, nên mọi thứ đi ra đều nằm trên đường chéo này. Ma trận $A^{\mathsf T}A$ là $\begin{pmatrix}2&2\\2&2\end{pmatrix}$, có trị riêng $4$ và $0$, nên các giá trị kỳ dị là $2$ và $0$. Đoạn thẳng vươn về mỗi phía $2$ đơn vị, tức là dài $4$.
:::

## Ghi chú lịch sử

**Hình elip trên mọi tấm bản đồ.** Năm 1859 và năm 1881, Nicolas Auguste Tissot công bố một nghiên cứu về việc bản đồ làm Trái Đất méo đi ra sao. Ông dùng đúng hình ảnh trong truyện này: một vòng tròn vô cùng nhỏ trên mặt đất thành một elip trên bản đồ. Tại hầu hết mọi điểm, có hai hướng vuông góc với nhau trên mặt đất mà lên bản đồ vẫn vuông góc, còn các cặp hướng khác thường cắt nhau theo một góc khác. Nếu tại điểm ấy bản đồ giữ nguyên mọi góc thì elip là một hình tròn. Elip ấy nay mang tên ông, gọi là elip Tissot. Đó chính là miếng bìa của Alice, với tấm bản đồ đóng vai cỗ máy.

*Nguồn: J. P. Snyder, "Map Projections: A Working Manual", U.S. Geological Survey Professional Paper 1395, 1987, trang 20 và 21.*

**Cái tên đến muộn.** Những con số này ra đời trước tên gọi của chúng. Eugenio Beltrami viết về chúng năm 1873, Camille Jordan năm 1874, James Joseph Sylvester năm 1889, và Sylvester gọi chúng là "canonical multipliers", tức là số nhân chính tắc. Cụm từ "singular value", giá trị kỳ dị, xuất hiện trong lĩnh vực này từ năm 1908, lúc đầu chưa hẳn mang nghĩa như bây giờ. Nghĩa ngày nay có trong một bài báo của F. Smithies năm 1938.

*Nguồn: J. Aldrich, trong "Earliest Known Uses of Some of the Words of Mathematics", mục chữ S, MacTutor.*
