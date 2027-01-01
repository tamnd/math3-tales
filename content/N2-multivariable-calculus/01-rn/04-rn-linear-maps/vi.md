---
title: Kéo giãn được đến đâu?
form: 2
quote: "Hình tròn vẫn là hình tròn. Chẳng qua là đang tựa vào cái gì đấy thôi."
by: "Oliver, nhân chuyện giặt giũ"
---

Bản đồ thì không nên đem giặt, bà Sevlumma thừa biết. Nhưng bản đồ của bà làm bằng một tấm vải cũ rất dễ giãn, còn đĩa súp thì của Oliver.

Bà là người vẽ bản đồ vùng núi này, và bà ưa ngăn nắp. Thế là bà giặt tấm bản đồ trong máng nước sau nhà, rồi kẹp nó vào hai thanh gỗ, một thanh dọc mép dưới, một thanh dọc mép trên. Thanh dưới được đóng đinh vào tường, còn thanh trên chỉ gác lên hai cái móc. Đêm ấy Euclid, con mèo đen, chọn thanh trên làm giường, và thanh gỗ trượt dần sang phải dưới bụng mèo. Sáng ra bản đồ đã khô, và nó nghiêng.

Mực còn nguyên, mà vết súp cũng còn nguyên. Trước đây nó là một hình tròn, cái giếng nằm ở giữa, bán kính một ô. Bây giờ nó là một quả trứng. Các ô vuông đã xiên đi, và con đường tới trạm hải quan trông rõ là dài hơn trước. Bà Sevlumma không hỏi ai làm chuyện này. Bà hỏi trên một tấm bản đồ như thế thì còn tin được điều gì: một con đường trên đó tệ nhất có thể đã dài ra bao nhiêu?

## Thanh gỗ làm gì với một mũi tên

Alice đặt ngón tay vào giữa vết súp và nhìn những sợi vải chạy từ tây sang đông. Cô đo mọi thứ từ chỗ ấy. Sợi nằm cao hơn ngón tay $1$ ô đã trượt sang đông $1$ ô, sợi cao hơn $2$ ô đã trượt $2$ ô. Các sợi ở dưới bị kéo ít hơn, nên nhìn từ ngón tay thì chúng lùi sang tây theo cùng kiểu ấy. Nhưng sợi nào vẫn cao hơn hay thấp hơn ngón tay đúng bằng trước. Vậy mũi tên $(x;y)$ đã trở thành $(x+y;y)$.

| Mũi tên trước khi giặt | Sau khi giặt | Độ dài trước | Độ dài sau |
|---|---|---:|---:|
| $(1;0)$, một ô sang đông | $(1;0)$ | $1$ | $1$ |
| $(0;1)$, một ô lên bắc | $(1;1)$ | $1$ | $\sqrt2\approx1{,}414$ |
| $(3;4)$, đường tới trạm hải quan | $(7;4)$ | $5$ | $\sqrt{65}\approx8{,}06$ |

![Hình 1. Tấm bản đồ trước và sau đêm ấy. Vết súp vốn là hình tròn, bây giờ là một hình bầu dục nằm nghiêng.](figs/01-vi.svg)

Cỗ máy biến mũi tên như thế là người quen cũ từ đại số của A1. Nó là một **ánh xạ tuyến tính**: tổng của hai mũi tên biến thành tổng của hai kết quả, và mũi tên gấp đôi biến thành kết quả gấp đôi. Vì vậy có thể ghi lại cả đêm ấy bằng bốn con số. Cột thứ nhất cho biết $(1;0)$ đi đâu, cột thứ hai cho biết $(0;1)$ đi đâu:

$$A=\begin{bmatrix}1&1\\0&1\end{bmatrix},\qquad A\mathbf x=(x+y;\,y).$$

Cũng vì vậy mà câu hỏi của bà không đến nỗi vô vọng. Có vô số con đường, nhưng con đường dài $5$ ô bị kéo giãn với cùng một hệ số như con đường dài $1$ ô theo cùng hướng. Cho nên chỉ cần hỏi mọi mũi tên có độ dài $1$. Đầu của chúng nằm trên mép vết súp, và hình bầu dục cho thấy ngay chúng đã ra sao. Lần đầu tiên đĩa súp có ích, và Oliver không quên nói điều ấy.

Hỏi thêm các mũi tên ngắn hơn cũng được. Kết quả chẳng đổi, vì mũi tên ngắn bằng nửa thì giặt xong cũng chỉ dài bằng nửa. Bởi thế trong khung ở cuối truyện có ghi "độ dài không quá $1$".

## Hãy hỏi mũi tên ở giữa

"Vậy thì là hướng bắc," Oliver nói. "Hướng đông vẫn là $1$. Hướng bắc được $1{,}414$. Còn hướng nào khác nữa đâu."

Nghe cũng có lý, vì mũi tên nào cũng ghép từ đông và bắc. Nhưng Alice vẫn hỏi thử một mũi tên ở giữa hai hướng ấy. Mũi tên chỉ đúng hướng đông bắc, có độ dài $1$, là $\frac1{\sqrt2}(1;1)$. Nó trở thành $\frac1{\sqrt2}(2;1)$, dài $\sqrt{\frac52}\approx1{,}581$. Thế là hơn hướng bắc.

Lý do nằm ở chuyện trượt. Mũi tên chỉ lên bắc bị đẩy ngang, mà đẩy ngang thì độ dài tăng chẳng mấy. Mũi tên đông bắc vốn đã ngả một phần về phía thanh gỗ kéo. Nhưng mũi tên ngả quá nhiều thì lại thấp, mà thanh gỗ kéo được là nhờ chiều cao của mũi tên. Vậy đâu đó ở giữa phải có một hướng tốt nhất.

![Hình 2. Độ dài sau khi giặt của một mũi tên vốn dài 1, cho từng hướng từ đông qua bắc sang tây.](figs/02-vi.svg)

Đỉnh của đường cong nằm gần $58{,}3°$, và con số ở đó khoảng $1{,}618$. Không có đường cong cũng bắt được nó. Hãy tìm một số $g$ có $1+g=g^2$; đó là $g=\frac{1+\sqrt5}2\approx1{,}618$. Bây giờ đem giặt mũi tên $(1;g)$. Nó trở thành $(1+g;g)=(g^2;g)=g\,(g;1)$, mà $(g;1)$ dài bằng $(1;g)$. Vậy mũi tên này dài ra đúng $g$ lần. Và không mũi tên nào hơn được thế. Độ dài sau khi giặt là $\sqrt{(x+y)^2+y^2}$. Từ $1+g=g^2$ suy ra $g^2-1=g$ và $g^2-2=g-1=\frac1g$, và dùng hai điều này khi khai triển thì ta được

$$g^2(x^2+y^2)-\bigl((x+y)^2+y^2\bigr)=g\left(x-\frac yg\right)^2.$$

Bên phải là $g$ nhân với một bình phương, không thể nhỏ hơn $0$.

::: {.verse}
**Mũi tên ở giữa**

| Bản đồ giặt đã khô mau,
| Chỉ là nghiêng hẳn từ đầu tới chân.
| "Hướng đông chẳng nhích nửa phân,
| Về phương bắc mới dài dần thêm ra."
| Nào hay ở giữa mới là
| Mũi tên dài nhất, vậy mà hỏi chưa?
| Hai phương hỏi thế là vừa?
| Hỏi vòng cho hết, đừng chừa một ai.
:::

## Một con số cho cả đêm

Độ dài lớn nhất mà một mũi tên dài $1$ có thể đạt tới được gọi là **chuẩn toán tử** của cỗ máy, viết là $\lVert A\rVert$. Ở đây nó là $g\approx1{,}618$. Trong Chương 13 của A1, ở truyện về ba cỗ máy của Alice, một đường tròn biến thành đường elip, và bán trục lớn của elip ấy là trị kỳ dị lớn nhất. Đó chính là con số này.

Ta được gì nhờ nó? Một lời hứa cho mọi mũi tên cùng một lúc:

$$\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert.$$

Con đường tới trạm hải quan dài $5$, nên sau khi giặt nó dài nhiều nhất $1{,}618\cdot5=8{,}09$. Thật ra nó dài $8{,}06$. Con đường ấy nằm gần đúng hướng tệ nhất.

Lời hứa còn lật ngược lại được. Nếu đẩy thanh gỗ về chỗ cũ, $(x;y)$ trở thành $(x-y;y)$, và cỗ máy này cũng có hệ số lớn nhất là $g$: vẫn cú kéo ấy, nhìn trong gương. Vậy con đường bây giờ đo được $L$ thì trước kia dài nhiều nhất $1{,}618\cdot L$, và ít nhất $L/1{,}618$. Bà Sevlumma ghi điều này vào lề bản đồ. Bản đồ không còn chính xác nữa, nhưng ta biết nó có thể sai đến đâu.

Lời hứa cũng đúng cho chuyến đi giữa hai nơi, vì $A\mathbf x-A\mathbf y=A(\mathbf x-\mathbf y)$. Hai hòn đá cách nhau nhiều nhất $0{,}01$ ô, tức một mét ngoài thực địa, thì sau khi giặt cách nhau nhiều nhất $0{,}01618$ ô trên bản đồ. Cái gì đã gần thì vẫn gần. Không cú kéo nào kiểu này xé được hai kẻ láng giềng ra khỏi nhau.

![Hình 3. Mũi tên dài nhất và mũi tên ngắn nhất của hình bầu dục. Trước khi giặt cả hai đều dài 1.](figs/03-vi.svg)

Mũi tên ngắn nhất của hình bầu dục dài $1/g\approx0{,}618$. Theo hướng ấy tấm vải đã hẹp lại. Hai mũi tên này vuông góc với nhau, trước khi giặt cũng thế mà sau khi giặt cũng thế. Vậy hình vuông cạnh $1$ nằm dọc theo chúng đã thành hình chữ nhật có hai cạnh $g$ và $1/g$. Nhưng các sợi vải chỉ trượt ngang, mà trượt ngang thì diện tích không đổi. Vì thế dài nhất nhân với ngắn nhất được $1$.

## Không cần tìm hướng tốt nhất

Tìm hướng tốt nhất thì mất công, mà với bốn con la thì chẳng vẽ nổi đường cong cho mọi hướng. Nhiều khi chỉ cần một con số chắc chắn đủ lớn, và nó nằm sẵn trong bốn con số của cỗ máy. Số thứ nhất của $A\mathbf x$ là tích vô hướng của hàng thứ nhất với $\mathbf x$. Theo bất đẳng thức Cauchy-Schwarz, bình phương của nó nhiều nhất bằng tổng các bình phương trong hàng nhân với $\lVert\mathbf x\rVert^2$. Hàng thứ hai cũng thế. Vậy ta bình phương mọi con số của cỗ máy, cộng lại, rồi lấy căn:

$$\lVert A\rVert\le\sqrt{1^2+1^2+0^2+1^2}=\sqrt3\approx1{,}732.$$

Cách này dùng được cho mọi bảng số, bao nhiêu hàng bao nhiêu cột cũng được. Nó còn cho thấy không có ánh xạ tuyến tính nào từ $\mathbb R^n$ sang $\mathbb R^m$ kéo giãn vô hạn độ.

![Hình 4. Những gì ta biết về hệ số lớn nhất, từng bước một.](figs/04-vi.svg)

"Hoặc là lấy số lớn nhất trong bảng," Oliver nói. "Ở đây là $1$, nhanh hơn nhiều." Con số ấy không bao giờ quá lớn. Mũi tên $(0;1)$ dài $1$ và biến thành cột thứ hai, mà một cột thì ít nhất cũng dài bằng số lớn nhất của nó. Cột nào cũng vậy, nên chuẩn toán tử ít nhất bằng số lớn nhất trong bảng. Nhưng số ấy có thể quá nhỏ, và càng nhiều la thì càng tệ. Dọc một con đường mòn có bốn căn nhà gỗ. Tối nào mỗi nhà cũng ghi lại xem cả bốn con la đã chở tổng cộng bao nhiêu bao. Cỗ máy này có bốn hàng, hàng nào cũng là $1;1;1;1$. Bây giờ giả sử có người đếm thừa cho mỗi con la một bao. Cái sai $(1;1;1;1)$ có độ dài $2$. Trong sổ của bốn nhà, nó thành $(4;4;4;4)$, dài $8$. Mọi con số trong bảng đều là $1$, vậy mà cái sai đã dài gấp $4$.

| Ta lấy số nào | Với bản đồ đã giặt | Với bốn căn nhà |
|---|---:|---:|
| Số lớn nhất trong bảng: có thể quá nhỏ | $1$ | $1$ |
| Chuẩn toán tử: vừa đúng | khoảng $1{,}618$ | $4$ |
| Căn của tổng mọi bình phương: chắc chắn đủ | khoảng $1{,}732$ | $4$ |

## Hai cỗ máy

Giả sử hai cỗ máy làm việc nối tiếp nhau. Máy thứ nhất làm mũi tên dài ra nhiều nhất $\lVert A\rVert$ lần, máy thứ hai làm kết quả dài ra nhiều nhất $\lVert B\rVert$ lần, vậy cả hai gộp lại nhiều nhất là $\lVert B\rVert\,\lVert A\rVert$ lần. Có khi ít hơn nhiều. Giặt và đẩy trả lại, mỗi việc có hệ số $1{,}618$, tích của chúng khoảng $2{,}618$. Nhưng ai làm cả hai việc thì lại có tấm bản đồ cũ, với hệ số $1$. Mũi tên tệ nhất của máy này chưa chắc là mũi tên tệ nhất của máy kia.

Con số này có phải cái thước thật thà để đo các cỗ máy không? Viên hải quan có ba quy tắc. Cỗ máy có hệ số $0$ thì biến mọi mũi tên thành $\mathbf 0$, nên chỉ riêng cỗ máy ấy có độ dài $0$. Nếu mọi số trong bảng được nhân với $c$ thì mọi kết quả dài gấp $\lvert c\rvert$ lần, và kết quả dài nhất cũng vậy. Còn nếu hai cỗ máy cùng kéo một mũi tên rồi ta cộng hai kết quả, thì hệ số lớn nhất không quá $\lVert A\rVert+\lVert B\rVert$; đó là bất đẳng thức tam giác cho từng mũi tên một. Vậy con số này tuân theo đủ ba quy tắc.

## Khi không có hệ số lớn nhất

Nếu bộ số dài vô tận thì ngay cả một cỗ máy tuyến tính cũng có thể không có con số như thế. Hãy lấy một cánh đồng tuyết gợn sóng, sóng cao $1$, và một cỗ máy cho biết ở mỗi chỗ tuyết dốc bao nhiêu. Máy này tuyến tính: cánh đồng cao gấp đôi thì nó báo dốc gấp đôi. Nhưng ta có thể dồn sóng lại cho mỗi lúc một sát nhau. Chiều cao của sóng vẫn là $1$, còn chỗ dốc nhất thì muốn dốc bao nhiêu cũng được.

![Hình 5. Những làn sóng cao bằng nhau. Một, hai và năm làn trên cùng một quãng đất, và độ dốc ở chỗ dốc nhất.](figs/05-vi.svg)

Trong $\mathbb R^n$ chuyện đó không thể xảy ra. Ở đấy mỗi mũi tên chỉ có $n$ số, bảng số của cỗ máy có chỗ kết thúc, và căn của tổng mọi bình phương trong bảng là một mức mà hệ số không vượt qua được.

## Con đường đã đi

![Hình 6. Từ một hình tròn nằm nghiêng tới một con số để hứa.](figs/06-vi.svg)

Bà Sevlumma không giặt vết súp thêm lần nào nữa. Bà vẽ quanh nó một nét mảnh. Ai cầm bản đồ lên cũng thấy hình bầu dục trước tiên, và biết nó ngả về hướng nào, ngả bao nhiêu. Bên dưới là mấy dòng chữ nhỏ của giáo sư Abel:

::: {.verse}
**Lời nhắn người đi đường**

| Bản đồ này vốn ngay hàng,
| Giặt xong, mèo ngủ, xiên sang một bề.
| Đường đi dài, ngắn, đừng chê,
| Sai nhiều nhất mấy, bên lề đã ghi.
| Vòng quanh mép súp mà đi,
| Tìm tên dài nhất, khó gì không ra.
| Chỗ gần vẫn cứ gần ta,
| Vết này là súp, người qua đừng chùi.
:::

Trên bản đồ, một mũi tên chỉ có hai con số, và ghi lại một con đường thì nhanh thôi. Sáng hôm sau họ sẽ lên các sườn dốc. Một sườn dốc trải ra mọi phía, và mũi tên trên đó nhiều không đếm xuể. Làm sao ghi lại cả một sườn dốc, khi trong sổ chỉ có một dòng cho nó?

## Bí mật toán học

> **Ánh xạ tuyến tính** từ $\mathbb R^n$ sang $\mathbb R^m$: một quy tắc $A$ có $A(\mathbf x+\mathbf y)=A\mathbf x+A\mathbf y$ và $A(c\,\mathbf x)=c\,A\mathbf x$. Nó được cho bởi một ma trận có $m$ hàng và $n$ cột; cột thứ $j$ là $A\mathbf e_j$.
>
> **Chuẩn toán tử:** $\lVert A\rVert$ là số lớn nhất trong các số $\lVert A\mathbf x\rVert$ với mọi $\mathbf x$ có $\lVert\mathbf x\rVert\le1$.
>
> **Lời hứa:** $\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$ với mỗi $\mathbf x$, và $\lVert A\rVert$ là số nhỏ nhất làm cho điều này đúng. Do đó $\lVert A\mathbf x-A\mathbf y\rVert\le\lVert A\rVert\,\lVert\mathbf x-\mathbf y\rVert$.
>
> **Chặn bằng ma trận:** $\max_{i,j}\lvert a_{ij}\rvert\le\lVert A\rVert\le\sqrt{\sum_{i,j}a_{ij}^2}$.
>
> **Quy tắc:** chuẩn toán tử là một chuẩn trên các ma trận có $m$ hàng và $n$ cột, và $\lVert BA\rVert\le\lVert B\rVert\,\lVert A\rVert$ khi $A$ làm trước rồi $B$ làm sau.

Ở đây $\mathbf e_j$ là mũi tên có số $1$ ở vị trí $j$ và số $0$ ở các vị trí khác, $a_{ij}$ là số ở hàng $i$, cột $j$, còn ký hiệu $\sum_{i,j}$ nghĩa là cộng qua mọi vị trí của ma trận. Thay cho "số lớn nhất", cuốn sổ tay toán viết $\sup$, cận trên nhỏ nhất. Ở đây đó vẫn là cùng một con số, vì số lớn nhất thật sự đạt được. Chương 13 của A1 đã chỉ ra điều này bằng trị kỳ dị.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ánh xạ tuyến tính | Một thanh gỗ trượt, mọi sợi vải trượt theo | Biết mọi mũi tên nhờ vài mũi tên |
| Chuẩn toán tử | Mũi tên dài nhất của hình bầu dục | Nói con đường tệ nhất bị kéo giãn bao nhiêu |
| Lời hứa | Dòng ghi ở lề bản đồ | Ước lượng độ dài thật, và cả cái sai |
| Gần vẫn gần | Hai hòn đá không bị xé rời | Dùng ánh xạ tuyến tính mà không lo |
| Chặn bằng ma trận | Căn của tổng mọi bình phương | Chắc chắn đủ mà không phải đi tìm |
| Hai cỗ máy | Giặt rồi đẩy trả lại | Nhân hai hệ số, và nói "nhiều nhất" |

## Thử nghĩ xem

1. Một cỗ máy biến $(x;y)$ thành $(3x;-5y)$. Chuẩn toán tử của nó là bao nhiêu? Còn cỗ máy chỉ xoay bản đồ thì sao?
2. Với cỗ máy $(x;y)\to(x+2y;\,2x+y)$, theo cách chặn bằng ma trận thì chuẩn toán tử nằm giữa hai số nào? Hãy thử mũi tên $(1;1)$.
3. Trên bản đồ đã giặt, một lối mòn đo được $3$. Oliver bảo chắc chắn trước kia nó ngắn hơn. Cậu nói có đúng không?

::: {.answers}
**Lời giải.** 1. Là $5$, đạt được ở $(0;1)$: độ dài là $\sqrt{9x^2+25y^2}$, nhiều nhất bằng $5\sqrt{x^2+y^2}$. Phép xoay giữ nguyên mọi độ dài, nên chuẩn của nó là $1$. 2. Giữa $2$ và $\sqrt{1+4+4+1}=\sqrt{10}\approx3{,}16$. Mũi tên $(1;1)$ trở thành $(3;3)$, tức là dài gấp $3$. Vậy chuẩn ít nhất là $3$, và thật ra nó đúng bằng $3$. 3. Không. Trước kia nó dài từ $3/1{,}618\approx1{,}85$ đến $3\cdot1{,}618\approx4{,}85$. Lối mòn nào nằm theo hướng mũi tên ngắn nhất của hình bầu dục thì đã ngắn đi.
:::

## Ghi chú lịch sử

**Mỗi nơi một đường elip.** Không ai ép phẳng được Trái Đất tròn mà không kéo giãn nó. Năm 1859 và năm 1881, Nicolas Auguste Tissot công bố một công trình nghiên cứu xem bản đồ làm méo Trái Đất đến mức nào. Ông nghĩ tới một đường tròn nhỏ quanh một nơi trên Trái Đất, nhỏ đến mức kích cỡ của nó chẳng đáng kể. Trên bản đồ, nó thành một đường elip. Trục lớn và trục nhỏ cho biết độ dài ở nơi ấy bị kéo giãn nhiều nhất và ít nhất bao nhiêu. Ngày nay có những bản đồ in cả dãy elip như thế. Bà Sevlumma chỉ cần một hình, vì ánh xạ tuyến tính kéo giãn ở đâu cũng như nhau.

*Nguồn: John P. Snyder, "Map Projections: A Working Manual", U.S. Geological Survey Professional Paper 1395, 1987, chương 4.*

**Chiếc ghế trong công viên.** Mùa xuân năm 1916, Hugo Steinhaus đi dạo trong một công viên ở Kraków và nghe từ một chiếc ghế dài có tiếng nói "độ đo Lebesgue". Ngồi ở đó là hai chàng trai, Stefan Banach và Otto Nikodym. Steinhaus kể cho Banach một câu hỏi mà ông làm mãi chưa xong, và sau vài ngày Banach đã có ý chính cho lời giải. Năm 1922 ông viết về những không gian mà mỗi điểm có thể là một hàm số, với một chuẩn tuân theo đủ ba quy tắc. Trong những không gian ấy số hướng là vô tận, và ở đó phải hỏi từng cỗ máy tuyến tính xem nó có hệ số lớn nhất hay không.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Stefan Banach", MacTutor History of Mathematics; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor.*
