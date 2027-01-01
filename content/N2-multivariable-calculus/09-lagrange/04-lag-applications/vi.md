---
title: Cái hộp lớn nhất còn lọt
form: 2
quote: "Quả trứng này không bán, không luộc và không được trèo lên."
by: "Biển trong vườn bảo tàng"
---

Ba đơn đặt hàng viết chung trên một tờ giấy, vì ở ga cuối cùng giấy rất đắt. Đơn thứ nhất của bảo tàng, nói về quả trứng. Đơn thứ hai của một bác nông dân cần nước. Đơn thứ ba chỉ là một hình vẽ, không ai ký tên. Bác sửa đường đọc cả ba rồi bảo rằng bác chỉ sửa đường, mà trong ba đơn này chẳng có con đường nào.

Cô bé Alice thì chưa chắc. Cả ba đơn đều hỏi chỗ tốt nhất, và trong cả ba đều có một thứ giữ chỗ ấy lại: một lớp vỏ, một con suối, một chiếc vòng. Liệu một quy tắc có trả lời được cả ba đơn khác nhau đến thế không?

## Đơn thứ nhất: quả trứng

Quả trứng của bảo tàng bằng đá và rỗng ruột. Hai đầu nó tròn như nhau, điều mà không con gà mái nào chấp nhận. Bên trong, trứng dài $4$ mét, rộng $3$ mét và cao $2$ mét. Bà giám đốc muốn cái hộp lớn nhất còn lọt, với các cạnh nằm theo chiều dài, chiều rộng và chiều cao của trứng.

Từ chính giữa ra đến vỏ, ba khoảng cách là $2$, $\frac32$ và $1$ mét. Nếu từ chính giữa cái hộp vươn $x$ mét theo chiều dài, $y$ mét theo chiều rộng và $z$ mét lên cao thì góc hộp phải nằm trên vỏ:

$$\frac{x^2}{4}+\frac{y^2}{9/4}+\frac{z^2}{1}=1$$

Hộp nằm đều về cả hai phía của điểm chính giữa, nên thể tích của nó là $2x\cdot2y\cdot2z=8xyz$.

![Hình 1. Quả trứng với cái hộp bên trong. Cả tám góc hộp đều chạm vỏ.](figs/01-vi.svg)

Oliver có ý kiến riêng về đồ nghề. Cậu nghĩ trứng dài thì hộp cũng phải dài, mà hộp dài thì để được cả cần câu của cậu. Cậu vẽ một cái hộp dài $3{,}58$ mét. Cần câu nằm vừa, và bên cạnh cần câu còn chỗ cho một đôi tất.

Hãy nhìn ba con số ở vế trái của quy định. Không số nào âm, và cộng lại chúng bằng $1$. Mỗi số cho biết một chiều được chia bao nhiêu trong số $1$ ấy. Ta gọi chúng là ba **phần chia** $p$, $q$ và $r$. Từ chúng tính ra các cạnh, chẳng hạn $x=2\sqrt p$, và thể tích là $8\cdot2\sqrt p\cdot\frac32\sqrt q\cdot\sqrt r=24\sqrt{pqr}$.

| Phần chia cho dài, rộng, cao | Các cạnh của hộp, tính bằng mét | Thể tích $24\sqrt{pqr}$ |
|---|---|---:|
| 0,8; 0,1; 0,1 (hộp của Oliver) | 3,58; 0,95; 0,63 | 2,15 m³ |
| 0,6; 0,3; 0,1 | 3,10; 1,64; 0,63 | 3,22 m³ |
| 0,5; 0,25; 0,25 | 2,83; 1,50; 1,00 | 4,24 m³ |
| $\frac13$; $\frac13$; $\frac13$ | 2,31; 1,73; 1,15 | **4,62 m³** |

![Hình 2. Bốn cái hộp cho cùng một quả trứng, vẽ theo cùng một tỉ lệ, và bên dưới là cách chia số 1.](figs/02-vi.svg)

Chia càng đều thì hộp càng to. Nhưng dòng cuối có phải là tốt nhất trong mọi cách chia không?

## Chia đều

Khi đã có các phần chia thì quả trứng không còn trong bài toán nữa. Ta tìm tích $pqr$ lớn nhất của ba số không âm thỏa mãn $p+q+r=1$. Mũi tên của quy định này ở đâu cũng là $(1;1;1)$. Mũi tên của tích là $(qr;\,pr;\,pq)$, vì nếu chỉ riêng $p$ tăng thì tích tăng gấp $qr$ lần mức tăng ấy. Vậy tại chỗ tốt nhất

$$qr=\lambda\qquad pr=\lambda\qquad pq=\lambda$$

Ở đó không phần chia nào bằng $0$, vì cái hộp không có bề rộng thì chẳng đựng được gì. Từ $qr=pr$ suy ra $q=p$, từ $pr=pq$ suy ra $r=q$. Ba phần chia bằng nhau, nên mỗi phần là $\frac13$, và dòng cuối của bảng thắng.

Còn thiếu một bước, chính là bước hay bị quên: có chắc là tồn tại cái hộp lớn nhất không? Mọi cách chia làm thành một hình tam giác kể cả các cạnh. Tam giác ấy bị chặn và chứa mọi điểm biên, nên theo Chương 2, trên đó tích có giá trị lớn nhất. Trên cạnh tam giác có một phần chia bằng $0$, nên tích cũng bằng $0$. Vậy giá trị lớn nhất nằm bên trong, mà bên trong thì các phương trình chỉ để lại một chỗ.

![Hình 3. Tam giác của mọi cách chia. Mỗi góc dành hết cho một chiều. Trên mỗi đường cong, tích ở đâu cũng như nhau.](figs/03-vi.svg)

Trứng dài nên hộp cũng dài hơn là cao, điều này Oliver nói đúng. Nhưng chiều nào cũng dùng cùng một tỉ lệ của khoảng mà quả trứng cho phép, đó là $\frac1{\sqrt3}$, tức khoảng $58$ phần trăm. Tỉ lệ ấy không phụ thuộc vào các số $2$, $\frac32$ và $1$, nên đúng với mọi quả trứng như vậy, dù gầy hay dẹt.

Từ cái hộp này còn rơi ra một điều nữa. Lấy ba số dương có tổng là $S$. Chia chúng cho $S$ thì được ba phần chia, mà tích của ba phần chia nhiều nhất là $\frac13\cdot\frac13\cdot\frac13$. Vậy tích của ba số ấy nhiều nhất là $\left(\frac S3\right)^3$. Thay ba số bằng $n$ số cũng được. Khi ấy có $n$ tích, mỗi tích bỏ đi một thừa số, phải bằng nhau, và một lần nữa mọi số phải bằng nhau. Đó là **bất đẳng thức giữa trung bình cộng và trung bình nhân**: căn bậc $n$ của tích không bao giờ lớn hơn tổng chia cho $n$, và hai bên chỉ bằng nhau khi mọi số bằng nhau.

## Đơn thứ hai: cái giếng

Giếng của bác nông dân ở $(0;2)$. Một con suối uốn cong theo đường $y=x^2$, và bản đồ lấy $100$ mét làm một đơn vị. Muốn ống dẫn nước ngắn nhất thì phải nối tới chỗ nào của suối?

"Cứ thẳng xuống," Oliver nói. "Hai trăm mét là tới đáy khúc cong." Nghe tự nhiên đến mức bác nông dân đã đi lấy xẻng.

Ta tìm giá trị nhỏ nhất của $f=x^2+(y-2)^2$, tức bình phương khoảng cách. Con suối là quy định $x^2-y=0$ với mũi tên $(2x;-1)$, không ở đâu bằng $0$. Vậy các phương trình là

$$2x=2\lambda x\qquad 2(y-2)=-\lambda\qquad y=x^2$$

Phương trình đầu để ngỏ hai lối. Một là $x=0$. Khi ấy ta ở $(0;0)$, đáy khúc cong, với $\lambda=4$. Hai là $\lambda=1$. Khi ấy $y-2=-\frac12$, nên $y=1{,}5$ và $x=\pm\sqrt{1{,}5}\approx\pm1{,}225$.

| Chỗ trên suối | Khoảng cách tới giếng |
|---|---:|
| $(0;0)$, chỗ của Oliver | 200 m |
| $(1;1)$ | khoảng 141 m |
| $(1{,}225;\ 1{,}5)$ | khoảng **132 m** |
| $(1{,}5;\ 2{,}25)$ | khoảng 152 m |

![Hình 4. Giếng và suối. Đường tròn nhỏ chạm suối ở hai chỗ gần nhất, và ống nước gặp suối theo góc vuông.](figs/04-vi.svg)

Chỗ của Oliver nghiệm đúng các phương trình mà vẫn sai. Từ đó nhích dọc suối về bên nào cũng lại gần giếng hơn, nên so với những chỗ sát bên, nó còn là chỗ xa nhất. Các phương trình chỉ biết rằng ở đó khoảng cách đang ngang. Chúng không nói khoảng cách ấy nhỏ nhất hay lớn nhất. Vì thế bước cuối cùng của phương pháp là so sánh.

Mà liệu có chỗ gần nhất không, khi con suối dài vô tận? Có. Ai muốn tìm chỗ gần hơn $200$ mét thì chỉ cần xét đoạn suối cách giếng không quá $200$ mét. Đoạn ấy bị chặn và chứa cả hai đầu của nó.

Bác sửa đường hỏi ống phải đặt theo hướng nào. Với $\lambda=1$, mũi tên từ giếng tới chỗ gần nhất bằng một nửa mũi tên của quy định, nên nó vuông góc với suối. Với mọi con đường trơn và mọi chỗ nằm ngoài đường cũng vậy: **lối ngắn nhất gặp đường theo góc vuông**, trừ khi con đường có điểm cuối và chỗ gần nhất lại chính là điểm cuối ấy.

## Đơn thứ ba: chiếc vòng trong lòng chảo

Trên hình vẽ là một lòng chảo, và quanh chỗ sâu nhất có một con đường, đúng là một đường tròn bán kính $1$. So với chỗ sâu nhất, mặt đất có độ cao

$$f=5x^2+4xy+2y^2$$

Trên đường, chỗ nào cao nhất, chỗ nào thấp nhất? Ở phía đông, tại $(1;0)$, độ cao là $5$. Ở phía bắc là $2$. Còn ở phía đông bắc, tại $x=y=\frac1{\sqrt2}$, độ cao là $5{,}5$, hơn cả hai nơi kia.

Quy định là $x^2+y^2=1$. Mũi tên của nó, $(2x;2y)$, chỉ thẳng ra ngoài. Mũi tên của độ cao là $(10x+4y;\,4x+4y)$. Chia đôi hai vế, các phương trình thành

$$\begin{pmatrix}5&2\\2&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\lambda\begin{pmatrix}x\\y\end{pmatrix}$$

Một người quen cũ của đại số tuyến tính đang đứng trong lòng chảo. Mũi tên nào chỉ bị ma trận kéo dài hay co lại mà không bị xoay lệch đi thì gọi là **vector riêng**, và hệ số kéo là **trị riêng**. Vậy nhân tử chính là một trị riêng. Chưa hết: nhân dòng trên với $x$, dòng dưới với $y$ rồi cộng lại. Vế trái là $f$, vế phải là $\lambda(x^2+y^2)=\lambda$. Số $\lambda$ cũng chính là độ cao.

Từ hai dòng suy ra $(5-\lambda)x=-2y$ và $(2-\lambda)y=-2x$, mà hai điều này chỉ khớp nhau khi $(5-\lambda)(2-\lambda)=4$. Tức là $\lambda^2-7\lambda+6=0$, nên $\lambda=6$ hoặc $\lambda=1$.

| | $\lambda$ | Chỗ trên vòng | Độ cao |
|---|---:|---|---:|
| cao nhất | 6 | $\pm\frac1{\sqrt5}(2;1)$ | 6 |
| thấp nhất | 1 | $\pm\frac1{\sqrt5}(1;-2)$ | 1 |

![Hình 5. Chiếc vòng và các đường mức của lòng chảo. Đường mức 6 chạm vòng từ phía ngoài, đường mức 1 chạm từ phía trong. Mũi tên đen là của chiếc vòng, mũi tên nâu là của độ cao.](figs/05-vi.svg)

Chiếc vòng có chỗ cao nhất, vì nó bị chặn và không thiếu điểm biên nào. Thế nên ma trận **phải** có một vector riêng, và ta biết điều đó trước khi tính bất cứ con số nào. Ở số chiều nào lý lẽ này cũng dùng được, miễn là ma trận đối xứng, tức là soi gương qua đường chéo thì vẫn y nguyên. Thiếu điều kiện ấy thì sai: phép quay mặt phẳng một góc vuông không để mũi tên nào nằm yên trên đường thẳng của nó. Ma trận của phép quay ấy không đối xứng.

## Con đường đã đi

![Hình 6. Ba đơn đặt hàng, một quy tắc.](figs/06-vi.svg)

Bảo tàng nhận được hộp. Bác nông dân đặt $132$ mét ống, nhưng theo thói quen vẫn vác xẻng ra đáy khúc cong. Riêng đơn thứ ba thì chẳng biết gửi hóa đơn cho ai.

::: {.verse}
**Cái hộp**

| Đóng dài thì hộp hẹp ghê,
| Cần câu vừa lọt, đồ nghề nằm sân.
| Đóng to chiều rộng, lùn dần,
| Chiếu hoa vừa trải, cái cân chẳng vào.
| Chia đều ba phía dài, cao,
| Xẻng, cưa, búa, thước, cái nào cũng yên.
:::

Trong cả ba đơn, chỗ tốt nhất đều phải nằm **trên** một thứ gì đó: trên vỏ trứng, trên suối, trên vòng. Hàng rào ngoài đồng phần lớn không như vậy. Ta có thể đứng sát rào, mà cũng có thể đứng bất cứ đâu trong đồng. Khi ấy hàng rào có còn giá nào không?

## Bí mật toán học

> **Cái hộp lớn nhất.** Trong mặt ellipsoid $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$, cái hộp lớn nhất có các cạnh song song với các trục có góc tại $\frac1{\sqrt3}(a;b;c)$ và có thể tích $\frac{8abc}{3\sqrt3}$.
>
> **Bất đẳng thức giữa trung bình cộng và trung bình nhân.** Với các số dương $x_1,\dots,x_n$,
> $$\sqrt[n]{x_1x_2\cdots x_n}\le\frac{x_1+x_2+\dots+x_n}{n},$$
> và dấu bằng chỉ xảy ra khi tất cả các số bằng nhau.
>
> **Lối ngắn nhất.** Nếu $\mathbf q$ là chỗ gần $\mathbf p$ nhất trên đường cong trơn $g=c$, với $\nabla g(\mathbf q)\ne\mathbf 0$, thì $\mathbf q-\mathbf p$ là một bội của $\nabla g(\mathbf q)$.
>
> **Trị riêng.** Cho $A$ là ma trận thực đối xứng. Trên tập mọi $\mathbf x$ có độ dài $1$, hàm số $\mathbf x\cdot A\mathbf x$ có giá trị lớn nhất và giá trị nhỏ nhất. Đó là trị riêng lớn nhất và trị riêng nhỏ nhất của $A$, và chúng đạt được tại các vector riêng.

Cách đọc các ký hiệu: ellipsoid là một quả cầu bị kéo $a$, $b$ và $c$ lần theo ba trục, như quả trứng của ta. $\sqrt[n]{\ }$ là căn bậc $n$. $A\mathbf x$ là ma trận nhân với mũi tên, và tích vô hướng với $\mathbf x$ biến nó thành một số, trong lòng chảo là $5x^2+4xy+2y^2$. Mọi trị riêng khác nằm giữa hai số ấy, vì tại một vector riêng có độ dài $1$, hàm số nhận giá trị đúng bằng trị riêng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chia đều | Cái hộp với ba phần một phần ba | Tìm tích lớn nhất khi tổng cố định |
| Trung bình cộng và trung bình nhân | Điểm chính giữa tam giác | So sánh tích với tổng |
| Góc vuông | Ống nước từ giếng | Nhận ra lối ngắn nhất |
| Ứng viên giả | Thẳng xuống đáy khúc cong | Nhớ so sánh ở bước cuối |
| Nhân tử là trị riêng | Chiếc vòng trong lòng chảo | Hiểu vì sao ma trận đối xứng có vector riêng |

## Thử nghĩ xem

1. Một sợi dây dài $12$ mét được căng thành hình chữ nhật. Dùng bất đẳng thức trên cho hai số để tìm diện tích lớn nhất.
2. Tìm giá trị lớn nhất của $xyz$ với $x,y,z\ge0$ và $x+y+z=6$.
3. Trên đường tròn $x^2+y^2=1$, tìm những chỗ cao nhất và thấp nhất của $f=2x^2+2xy+2y^2$.

::: {.answers}
**Lời giải.** 1. Hai cạnh kề nhau có tổng bằng $6$. Căn bậc hai của tích nhiều nhất là $\frac62=3$, nên diện tích nhiều nhất là $9$ mét vuông, và chỉ hình vuông đạt được. 2. Trung bình cộng là $2$, nên tích nhiều nhất là $2^3=8$, đạt tại $(2;2;2)$. 3. Chia đôi hai vế thì được $2x+y=\lambda x$ và $x+2y=\lambda y$. Vậy $(2-\lambda)^2=1$, cho $\lambda=3$ với $x=y=\pm\frac1{\sqrt2}$ và $\lambda=1$ với $x=-y=\pm\frac1{\sqrt2}$. Độ cao lớn nhất là $3$, nhỏ nhất là $1$.
:::

## Ghi chú lịch sử

**Ai cũng được cùng một đường viền.** Nhà toán học Hy Lạp Zenodorus viết một cuốn luận về những hình có đường viền dài bằng nhau. Cuốn ấy đã mất. Ta biết nội dung của nó vì Theon xứ Alexandria có trích lại, còn Pappus dùng nó trong quyển thứ năm của bộ sách của mình. Zenodorus chỉ ra rằng trong các đa giác có cùng chu vi và cùng số cạnh, đa giác đều có diện tích lớn nhất, và hình tròn lớn hơn mọi đa giác đều có cùng chu vi. Ông cũng xét cả vật thể trong không gian và quả cầu. Vậy là chia đều đã thắng từ rất lâu, trước khi có ai dùng nhân tử để chứng minh.

*Nguồn: "Zenodorus", MacTutor History of Mathematics Archive.*
