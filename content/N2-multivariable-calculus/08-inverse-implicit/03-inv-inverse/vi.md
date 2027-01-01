---
title: Đi rồi về
form: 2
quote: "Tôi dẫn người ta đi, rồi tôi dẫn người ta về. Chẳng hiểu sao ai cũng chỉ trả công cho lượt đi."
by: "Cuộn dây trong túi người vẽ bản đồ"
---

Trong sương mù, một tiếng gọi nghe như vọng lại từ khắp nơi, nên cô bé Alice đã ba lần chạy đi đón Oliver, mỗi lần một hướng.

Sau đó cô làm điều đáng lẽ phải làm trước tiên: bám lấy một thứ chắc chắn. Từ cọc sắt có một sợi dây đo dẫn đến tảng đá hôm trước có cái mũ. Cô lần theo dây cho đến khi chạm tay vào hai số ghi bằng phấn: $0{,}75$ và $1$. Tảng đá này cách cọc $1$ về phía đông và $\frac12$ về phía bắc, tính bằng trăm bước chân. Đâu đó ngoài kia, Oliver ngồi cạnh một hòn đá nhỏ có hai số $0{,}8$ và $1{,}1$, và đang giữ giọng.

"Hai số ấy gần giống hai số ở đây," Alice gọi với về chỗ giáo sư Abel đang đứng cạnh cây cọc. "Nhưng cháu có đi dọc theo một con số được đâu ạ." Hai số dưới tay cô, hai số từ trong sương vọng ra. Làm sao đổi chúng thành những bước chân?

## Năm bước

Alice có một thứ đáng tin hơn đôi tai. Ở câu chuyện đầu của chương này, cô đã ghi lại bảng gồm bốn độ dốc tại tảng đá ấy. Ai đi một đoạn nhỏ từ đây, $h$ về phía đông và $k$ về phía bắc, thì số thứ nhất đổi khoảng $2h-k$, số thứ hai đổi khoảng $h+2k$. Đó là đường từ bước chân đến con số. Giờ cô cần đường từ con số về bước chân.

Hai số phải đổi $0{,}8-0{,}75=0{,}05$ và $1{,}1-1=0{,}1$. Vậy $h$ và $k$ phải thỏa mãn hai phương trình:

$$2h-k=0{,}05,\qquad h+2k=0{,}1.$$

Lấy hai lần dòng đầu cộng với dòng sau thì được $5h=0{,}2$, suy ra $h=0{,}04$ và $k=0{,}03$. Theo đơn vị của bãi đá, đó là $4$ bước về đông và $3$ bước về bắc, còn đi thẳng thì là $5$ bước.

![Hình 1. Bên trái: đoạn đường Alice cần tìm, tính bằng bước chân từ tảng đá có mũ. Bên phải: độ thay đổi của hai số, điều cô đã biết. Bảng độ dốc dẫn từ trái sang phải, còn cô dùng nó từ phải sang trái.](figs/01-vi.svg)

Cô đi bốn bước rồi ba bước, đưa tay ra và túm được một cái khăn quàng. Oliver ở trong cái khăn ấy.

Alice thì mừng, còn cô Sevlumma, người vẽ bản đồ, thì chưa. Cô muốn ghi hòn đá nhỏ vào bản đồ, nên cô tính thử cho chỗ mà cái bảng đã chỉ, $(1{,}04;\ 0{,}53)$:

$$1{,}04^2-0{,}53^2=0{,}8007,\qquad 2\cdot1{,}04\cdot0{,}53=1{,}1024.$$

Nhưng trên đá ghi $0{,}8$ và $1{,}1$, mà cô Sevlumma thì không làm tròn bao giờ. Vậy hòn đá không nằm đúng ở đó. Alice cứ nghĩ rằng một cái bảng đã lật ngược được thì sẽ dẫn đến đúng đích. Nhưng cái bảng ấy là của tảng đá có mũ, và càng bước xa tảng đá thì độ dốc thật càng khác với độ dốc trong bảng.

## Làm lại lần nữa

Ở chỗ mới, hai số còn phải đổi $0{,}8-0{,}8007=-0{,}0007$ và $1{,}1-1{,}1024=-0{,}0024$. Bảng của tảng đá có mũ đổi chúng thành $-0{,}00076$ về phía đông và $-0{,}00082$ về phía bắc, chừng một phần mười bước chân. Ta đến $(1{,}03924;\ 0{,}52918)$, và ở đó hai số đã đúng đến ba chữ số sau dấu phẩy. Cô Sevlumma muốn lặp lại bao nhiêu lần cũng được. Trên bản đồ của cô, hòn đá giờ nằm ở $(1{,}0393;\ 0{,}5292)$.

Đây chính là quy tắc "nhìn, rồi đi tới" mà câu chuyện trước đã hỏi ở cuối. Đứng ở một chỗ. Đọc hai số của chỗ ấy. So với hai số mình muốn. Đổi phần chênh lệch thành một đoạn đường, lần nào cũng dùng cùng một cái bảng. Rồi đi. Ai đã đứng đúng chỗ thì thấy chênh lệch bằng $0$ và không bị đưa đi đâu nữa. Cái đích là một điểm bất động của quy tắc.

Muốn thấy quy tắc làm việc thì cần một hòn đá xa hơn. Cô Sevlumma nêu một hòn có hai số $0{,}5$ và $1{,}5$. Lần này Alice ngồi trong nhà gỗ và chỉ tính:

| Bước | Chỗ đứng | Hai số ở đó | Còn cách, bằng bước chân |
|---|---|---|---|
| 0 | $(1;\ 0{,}5)$ | $0{,}75$ và $1$ | khoảng $23{,}6$ |
| 1 | $(1;\ 0{,}75)$ | $0{,}4375$ và $1{,}5$ | khoảng $2{,}5$ |
| 2 | $(1{,}025;\ 0{,}7375)$ | $0{,}5067$ và $1{,}5119$ | khoảng $0{,}54$ |
| 3 | $(1{,}0199;\ 0{,}7341)$ | $0{,}5014$ và $1{,}4975$ | khoảng $0{,}11$ |
| 4 | $(1{,}0199;\ 0{,}7354)$ | $0{,}4994$ và $1{,}5000$ | khoảng $0{,}02$ |

![Hình 2. Bên trái, trên bãi đá: các đoạn đi từ tảng đá có mũ đến hòn đá ở (1,0201; 0,7352), trong hình tròn bán kính 56 bước. Bên phải, cũng những đoạn ấy, vẽ bằng hai số: bắt đầu từ 0,75 và 1, đi đến 0,5 và 1,5.](figs/02-vi.svg)

Muốn điền cột cuối thì phải biết đích, và ở đây ta tính được nó như trong câu chuyện đầu. Alice thì không cần đến. Nhìn cột thứ ba, cô đã thấy mình đang đến gần.

## Một cái bảng với được bao xa?

Có phải lúc nào cũng suôn sẻ như thế không? Câu chuyện trước đã cho biết cần hỏi gì. Quy tắc có đưa hai chỗ bất kỳ lại gần nhau theo một hệ số cố định không, và có giữ mọi người ở trong nhà không?

Hai người đứng cách nhau một đoạn nhỏ và cùng đi theo quy tắc. Nếu chỗ họ đứng khớp đúng với cái bảng thì họ gặp nhau ngay. Vậy khoảng cách còn lại giữa hai người chỉ do sai số của cái bảng mà ra.

Lấy chỗ $(1+h;\ \frac12+k)$, cách tảng đá có mũ một khoảng $u=\sqrt{h^2+k^2}$. Bốn độ dốc ở đó là $2x$, $-2y$, $2y$, $2x$. Trừ đi bốn độ dốc $2;\ -1;\ 1;\ 2$ của tảng đá có mũ, ta còn lại sai số:

$$\begin{pmatrix}2h&-2k\\2k&2h\end{pmatrix}.$$

Đoạn đi $s$ về đông và $t$ về bắc qua bảng này cho hai số $2hs-2kt$ và $2ks+2ht$. Tổng bình phương của chúng là $4(h^2+k^2)(s^2+t^2)$, nên sai số dài gấp $2u$ lần đoạn đi. Sau đó quy tắc đổi sai số ấy thành bước chân. Bảng của tảng đá có mũ kéo mọi độ dài lên $\sqrt5$ lần, vì $(2s-t)^2+(s+2t)^2=5(s^2+t^2)$, nên khi lật ngược, nó chia mọi độ dài cho $\sqrt5$. Vậy quy tắc nhân khoảng cách nhỏ giữa hai người với $\frac{2u}{\sqrt5}$. Theo Chương 5, với những khoảng cách lớn hơn, số ấy vẫn là một chặn trên, miễn là cả hai người cách tảng đá có mũ không quá $u$:

| Cách tảng đá có mũ, bằng bước chân | $5$ | $25$ | $56$ | $112$ |
|---|---|---|---|---|
| Hệ số của quy tắc | $0{,}04$ | $0{,}22$ | $0{,}50$ | $1$ |

Ngay tại tảng đá thì hệ số là $0$, vì ở đó cái bảng khớp hoàn toàn. Đến $112$ bước, hệ số đã lên tới $1$. Mà cách đó $112$ bước chính là cái cọc, nơi định thức bằng $0$ và các cặp sinh đôi gặp nhau.

![Hình 3. Hệ số của quy tắc tăng theo khoảng cách đến tảng đá có mũ. Ở 56 bước nó là một nửa, ở 112 bước nó là 1.](figs/03-vi.svg)

Hãy vẽ hình tròn bán kính $56$ bước quanh tảng đá có mũ. Trong hình tròn ấy, sau mỗi bước sai số chỉ còn không quá một nửa. Theo cách kiểm tra ở câu chuyện trước, không ai ra khỏi hình tròn nếu tâm chỉ dời đi nhiều nhất nửa bán kính, tức $28$ bước. Đoạn đi đầu tiên dài bằng độ thay đổi của hai số chia cho $\sqrt5$. Vì thế quy tắc dùng được cho mọi cặp số cách cặp $0{,}75$ và $1$ nhiều nhất $0{,}625$. Đó là hình tròn lớn bên phải trong Hình 2. Với mỗi cặp số trong đó, có đúng một chỗ cách tảng đá không quá $56$ bước, và ta có cách đi tới.

Oliver hỏi nếu có người gọi từ cạnh con ốc sên thì sao. Tảng đá của cậu ở bên kia cọc cũng có hai số $0{,}75$ và $1$. Khi ấy quy tắc dẫn đến chỗ sinh đôi ở phía Alice, vì nó chỉ biết hai số. Mấy chữ "quanh tảng đá này" là một phần của lời hứa.

## Quy tắc nào cũng được, tảng đá nào cũng được

Ta mới dùng rất ít điều riêng của hai số do cô Sevlumma nghĩ ra. Hãy lấy một quy tắc bất kỳ biến $n$ số thành $n$ số, và một chỗ mà định thức của bảng độ dốc khác $0$. Ở đó ta lật ngược được cái bảng, rồi viết ra cùng quy tắc "nhìn, so, đi" ấy. Ngay tại chỗ này hệ số của nó là $0$. Nếu các độ dốc thay đổi liên tục thì trong một hình tròn nào đó, có thể nhỏ, hệ số vẫn không quá $\frac12$. Phần còn lại là việc của nguyên lý ánh xạ co: mỗi bộ số gần bộ cũ ứng với đúng một chỗ gần chỗ cũ.

Đó là **định lý hàm ngược**, và đây cũng là lý do mà câu chuyện đầu còn nợ ta.

Định lý còn cho biết độ dốc của đường về. Đi rồi lại về thì không có gì thay đổi, nên theo quy tắc đạo hàm của hàm hợp ở Chương 5, hai bảng nhân với nhau phải ra bảng $I$, bảng không làm thay đổi gì. Tại tảng đá có mũ, đường về có bảng

$$\frac15\begin{pmatrix}2&1\\-1&2\end{pmatrix}.$$

Nhưng đường về có độ dốc hay không đã? Có, và ở đây ta tạm tin như thế. Chứng minh nằm trong cuốn sách toán đi kèm bộ truyện này.

## Hai cách lạc mất đường về

**Định thức bằng $0$.** Tại cái cọc, bảng chỉ toàn số $0$. Hai chỗ đối diện nhau, gần cọc đến đâu cũng vậy, luôn có hai số giống nhau, và không có đường về.

**Độ dốc nhảy lung tung.** Chuyện này chỉ cần hàm một biến là đủ thấy. Lấy hàm số có $f(0)=0$, còn ở những chỗ khác thì

$$f(x)=x+2x^2\sin\frac1x.$$

Tại $0$ nó có độ dốc $1$, vì phần sau nhiều nhất là $2x^2$, quá bé so với $x$. Ta tưởng nó đi lên ở đó. Nhưng ở ngoài điểm $0$, độ dốc của nó là

$$f'(x)=1+4x\sin\frac1x-2\cos\frac1x.$$

Tại $x=\frac1{2\pi}$, $\frac1{4\pi}$, $\frac1{6\pi}$ và cứ thế, sin bằng $0$ còn cosin bằng $1$, nên độ dốc là $-1$. Xen giữa, tại $\frac1{3\pi}$, $\frac1{5\pi}$ và cứ thế, cosin bằng $-1$ và độ dốc là $3$. Nhìn gần $0$ đến đâu, ta cũng thấy đường cong lên rồi xuống rồi lại lên, và đi qua cùng một độ cao mấy lần. Không đoạn nào chứa $0$ ở bên trong mà có đường về. Độ dốc tại $0$ có thật và khác $0$, nhưng nó chẳng cho biết gì về các chỗ bên cạnh.

![Hình 4. Đường cong x + 2x² sin(1/x) ở gần 0, và bên phải là mẩu nằm trong ô vuông nhỏ, phóng to bốn mươi lần. Ở đó nó cũng lên rồi xuống. Ở bên trái, mức nét đứt gặp đường cong ba lần.](figs/04-vi.svg)

## Bức ảnh được nắn thẳng

Máy ảnh có ống kính góc rộng làm cong các đường thẳng, nhất là ở gần mép ảnh. Người làm ống kính biết rõ chiều đi: một điểm đáng lẽ cách tâm ảnh một khoảng $u$ thì lại rơi vào chỗ cách tâm, chẳng hạn, $u-\frac{u^3}{10}$. Ai muốn nắn lại bức ảnh thì cần đường về. Trong ảnh có một điểm cách tâm $0{,}9$. Chỗ đúng của nó ở đâu?

Các chương trình nắn ảnh có thể làm như Alice. Chúng bắt đầu với $0{,}9$, xem ống kính sẽ đưa số ấy đến đâu, rồi cộng thêm phần còn thiếu. Lần này bảng đường về chỉ là số $1$, tức độ dốc ở tâm ảnh lật ngược lại:

| Bước | Số đoán $u$ | Ống kính đưa đến | Còn thiếu |
|---|---|---|---|
| 0 | $0{,}9$ | $0{,}8271$ | $0{,}0729$ |
| 1 | $0{,}9729$ | $0{,}8808$ | $0{,}0192$ |
| 2 | $0{,}9921$ | $0{,}8944$ | $0{,}0056$ |
| 3 | $0{,}9976$ | $0{,}8983$ | $0{,}0017$ |

Các số đoán tiến đến $1$, và quả thật $1-\frac1{10}=0{,}9$.

![Hình 5. Bên trái: ống kính biến một lưới ô vuông thành thế này. Bên phải: lưới được tính ngược trở lại, từng điểm một, chỉ bằng mấy bước như trên.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Quy tắc dẫn từ hai số trở về chỗ đứng.](figs/06-vi.svg)

::: {.verse}
**Một cái bảng thôi**

| Hai con số ở tay tôi,
| Hai con số bạn gọi rồi, khác nhau.
| Bảng tôi lật ngược từ lâu
| Đổi phần chênh ấy thành câu chỉ đường.
|
| Đi rồi đọc lại tinh tường,
| Còn sai chút ít, chuyện thường, bạn ơi.
| Vẫn nguyên tấm bảng ấy thôi,
| Thêm vài lượt nữa, tới nơi bạn ngồi.
|
| Nhưng đừng đứng tít chân trời,
| Bảng này chỉ đúng quanh nơi đá này.
:::

Chiều đến, sương chìm xuống thung lũng, và lần đầu tiên trong ngày người ta nhìn được xa. Cô Sevlumma đứng trước nhà gỗ, đưa bút chì trong không khí lần theo một đường mức của mình: đường $1400$ mét, chạy vòng quanh đỉnh núi. Ai đi dọc theo đường này chỉ phải theo một con số, không phải hai. Vậy cứ bước một bước về đông thì hẳn có một bước về bắc để giữ nguyên độ cao. Chỉ nhìn một chỗ thôi, liệu có biết được bước ấy dài bao nhiêu không?

## Bí mật toán học

> **Định lý hàm ngược:** cho $\mathbf f\colon U\to\mathbb R^n$ thuộc lớp $C^1$ trên tập mở $U\subseteq\mathbb R^n$, và $D\mathbf f(\mathbf a)$ khả nghịch. Khi đó có tập mở $V$ chứa $\mathbf a$ và tập mở $W$ chứa $\mathbf f(\mathbf a)$ sao cho $\mathbf f$ là song ánh từ $V$ lên $W$, và ánh xạ ngược $\mathbf g\colon W\to V$ cũng thuộc lớp $C^1$.
>
> **Độ dốc của đường về:** $D\mathbf g(\mathbf y)=D\mathbf f(\mathbf g(\mathbf y))^{-1}$ với mọi $\mathbf y$ thuộc $W$.
>
> **Quy tắc:** với $A=D\mathbf f(\mathbf a)$, nghiệm của $\mathbf f(\mathbf x)=\mathbf y$ là điểm bất động của $\boldsymbol\varphi(\mathbf x)=\mathbf x+A^{-1}(\mathbf y-\mathbf f(\mathbf x))$.
>
> **Với được bao xa:** nếu $\lVert A^{-1}\rVert\,\lVert D\mathbf f(\mathbf x)-A\rVert\le\frac12$ trên hình cầu đóng tâm $\mathbf a$, bán kính $r$, thì quy tắc tìm được nghiệm với mỗi $\mathbf y$ thỏa mãn $\lVert A^{-1}(\mathbf y-\mathbf f(\mathbf a))\rVert<\frac r2$.

"Thuộc lớp $C^1$" nghĩa là mọi đạo hàm riêng đều có và đều liên tục. "Mở" nghĩa là quanh mỗi điểm của tập vẫn còn một hình cầu nhỏ nằm trong tập. $A^{-1}$ là ma trận nghịch đảo, tức cái bảng đã lật ngược. Ma trận Jacobi của $\boldsymbol\varphi$ là $I-A^{-1}D\mathbf f(\mathbf x)=A^{-1}(A-D\mathbf f(\mathbf x))$, và tích hai chuẩn ở dòng cuối chặn chuẩn của nó. Nếu $\mathbf f$ có các đạo hàm cấp cao hơn liên tục thì $\mathbf g$ cũng vậy, đến cùng cấp ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lật ngược cái bảng | Cái khăn quàng cách năm bước | Đổi chênh lệch giữa các số thành bước chân |
| Lặp lại với cùng một bảng | Đứng, đọc, so, rồi đi | Sau mỗi lần, sai số chỉ còn không quá một nửa |
| Định lý hàm ngược | Một cái bảng trên một tảng đá | Biết rằng quanh đây có đúng một chỗ |
| Bán kính $r$ | Hình tròn 56 bước | Nói rõ "quanh đây" là gần đến đâu |
| $D\mathbf g=(D\mathbf f)^{-1}$ | Đi rồi về, không gì thay đổi | Tìm độ dốc của đường về mà không cần công thức của nó |
| $x+2x^2\sin\frac1x$ | Đường cong run rẩy về $0$ | Thấy vì sao độ dốc phải thay đổi liên tục |

## Thử nghĩ xem

1. Có người biến $(x;\ y)$ thành hai số $x+y^2$ và $y+x^2$. Bảng độ dốc tại $(0;\ 0)$ là gì, và hai số $0{,}01$ và $0{,}02$ ứng với chỗ nào, gần đúng? Hãy làm thêm một bước nữa theo quy tắc.
2. Alice ngồi ở tảng đá có mũ và nghe thấy hai số $0{,}95$ và $1{,}4$. Bước đầu tiên đưa cô đến đâu? Tiếng gọi này có nằm trong hình tròn mà ở đó quy tắc chắc chắn dùng được không?
3. Oliver muốn giải $x+\frac12\sin x=1$. Phương trình này có mấy nghiệm? Hãy nhìn độ dốc của vế trái.

::: {.answers}
**Lời giải.** 1. Bảng là $I$, nên số đoán đầu là $(0{,}01;\ 0{,}02)$. Ở đó hai số là $0{,}0104$ và $0{,}0201$. Số đoán thứ hai là $(0{,}0096;\ 0{,}0199)$. 2. Hai số đổi $0{,}2$ và $0{,}4$, nên $h=0{,}16$ và $k=0{,}12$, và đoạn đi đầu dài $20$ bước chân. Độ thay đổi dài $\sqrt{0{,}2}\approx0{,}447$, nhỏ hơn $0{,}625$, nên tiếng gọi nằm trong hình tròn. 3. Đúng một nghiệm. Độ dốc là $1+\frac12\cos x$, nằm giữa $\frac12$ và $\frac32$. Vì thế vế trái đi lên suốt từ những giá trị thấp nhất đến những giá trị cao nhất, và nhận giá trị $1$ đúng một lần.
:::

## Ghi chú lịch sử

**Hai tờ giấy thay cho hai câu trả lời.** Những con số ứng với hai chỗ, như số phấn trên bãi đá, đã gây phiền phức suốt một thời gian dài. Bernhard Riemann bàn đến chúng trong luận án tiến sĩ do Gauss hướng dẫn, nộp ở Göttingen năm 1851. Ngày nay người ta gọi đó là mặt Riemann. Với hai số của cô Sevlumma, mặt ấy gồm hai tờ nằm chồng lên nhau và dính nhau ở chỗ cái cọc. Trên đó mỗi chỗ của bãi đá có một điểm riêng, nên có một đường về cho cả mặt. Chỉ ở điểm ứng với cái cọc thì nó không có độ dốc. Cho hai số chạy một vòng quanh điểm $(0;\ 0)$, ta sang đến tờ bên kia, và cũng là sang đến chỗ sinh đôi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Friedrich Bernhard Riemann", MacTutor.*

**Đặt một dãy dễ cạnh một dãy khó.** Năm 1936, Leonid Kantorovich viết về phương pháp xấp xỉ liên tiếp, cách người ta vẫn dùng để chứng minh các phương trình có nghiệm. Ông nhận xét rằng các chứng minh ấy luôn dựa vào một điều: cạnh phương trình khó, ta đặt một phương trình đơn giản, giải được, mà các bước của nó dài ít nhất bằng các bước của phương trình khó. Ta cũng đã làm như vậy. Ta không biết từng đoạn đi của Alice dài bao nhiêu, nhưng không đoạn nào dài quá nửa đoạn trước. Vậy cả quãng đường không dài quá đoạn đầu nhân với $1+\frac12+\frac14+\frac18+\cdots=2$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Leonid Vitalyevich Kantorovich", MacTutor.*
