---
title: Hai tảng đá, một điểm
form: 2
quote: "Tôi chưa lạc đường bao giờ. Chỉ thỉnh thoảng tôi đứng ở một chỗ khác, mà tả ra thì y hệt chỗ cũ."
by: "Một tấm biển chỉ đường rơi khỏi xe"
---

Cô Sevlumma, người vẽ bản đồ, bị mất mũ, và cô biết rất rõ mũ đang ở đâu. Nó nằm trên tảng đá mang hai số $0{,}75$ và $1$.

Phía trên nhà gỗ có một bãi đá rộng, đá nằm rải rác khắp nơi, chính giữa cắm một cây cọc sắt. Mùa hè nọ, cô Sevlumma đi từ cọc đến từng tảng đá và đếm, cứ trăm bước là một đơn vị, xem nó cách cọc bao xa về phía đông và bao xa về phía bắc. Tảng đá nào ở phía đông $x$, phía bắc $y$ thì cô lấy phấn ghi hai số $x^2-y^2$ và $2xy$, để người khác đừng tìm ra dễ quá.

Hôm nay bãi đá đầy sương mù, mà cô lại cần cái mũ. Cô bé Alice đi về phía đông cây cọc, Oliver đi về phía tây, cả hai lom khom đọc chữ phấn trên từng tảng đá. Một khắc sau, hai giọng cùng reo lên một lúc: "Đây rồi!" Alice đứng bên một tảng đá ghi $0{,}75$ và $1$, trên đó có cái mũ. Oliver cũng đứng bên một tảng đá ghi $0{,}75$ và $1$, trên đó có một con ốc sên. Ai nhầm đây: cô Sevlumma, sương mù, hay hai số kia?

## Hai tảng đá, một dòng phấn

Giáo sư Abel vẫn đứng chờ bên cây cọc. Hai bạn đi về phía ông và đếm bước. Tảng đá của Alice ở phía đông $1$, phía bắc $\frac12$. Tảng của Oliver ở phía tây và phía nam, cũng xa đúng chừng ấy, mà tây và nam thì ta ghi dấu trừ. Rồi họ làm lại phép tính của cô Sevlumma cho cả hai tảng.

| Tảng đá | Đông, bắc | $x^2-y^2$ | $2xy$ |
|---|---|---|---|
| của Alice | $(1;\ \frac12)$ | $1-\frac14=\frac34$ | $2\cdot1\cdot\frac12=1$ |
| của Oliver | $(-1;\ -\frac12)$ | $1-\frac14=\frac34$ | $2\cdot(-1)\cdot(-\frac12)=1$ |

Chẳng ai nhầm cả. Bình phương thì mất dấu trừ, còn trong một tích, hai dấu trừ khử nhau. Thế nên mỗi chỗ có chung hai số với chỗ đối diện, tức là chỗ ở bên kia cây cọc và cách cọc cũng xa như vậy. Ta gọi hai chỗ như thế là một cặp sinh đôi.

![Hình 1. Bãi đá nhìn từ trên cao. Mỗi tảng đá có hai số của nó. Hãy tìm các cặp giống nhau: cây cọc nằm chính giữa mỗi cặp.](figs/01-vi.svg)

Liệu có tảng thứ ba cũng mang hai số ấy không? Bình phương cả hai số rồi cộng lại. Bình phương thứ nhất là $x^4-2x^2y^2+y^4$, bình phương thứ hai là $4x^2y^2$. Cộng lại được $x^4+2x^2y^2+y^4$, nên

$$(x^2-y^2)^2+(2xy)^2=(x^2+y^2)^2.$$

Với tảng đá của ta, vế trái là $\frac9{16}+1=\frac{25}{16}$, vậy $x^2+y^2=\frac54$. Ta lại biết $x^2-y^2=\frac34$. Cộng hai dòng rồi chia đôi, trừ hai dòng rồi chia đôi: $x^2=1$ và $y^2=\frac14$. Vì $2xy$ dương nên $x$ và $y$ cùng dấu, và chỉ còn lại hai tảng đá. Cách tính này dùng được cho mọi cặp số. Do đó cặp số nào cũng là của một chỗ có thật, và chỗ ấy có đúng một chỗ sinh đôi với nó. Riêng cây cọc thì sinh đôi với chính mình.

::: {.verse}
**Người tìm được ốc sên**

| Mò từng tảng đá trong sương,
| Theo hai số phấn, lần đường tới đây.
| Mũ không thấy, chỉ thấy ngay
| Ốc sên một chú ngủ say hiền lành.
|
| Tính đi tính lại rành rành:
| Bên kia cọc sắt, đá xanh một hòn.
| Cách hai trăm bước có hơn
| Mà hai dòng phấn vẫn còn như nhau.
:::

## Trong tầm mắt giữa sương mù

"Thế thì dòng phấn chẳng dùng được vào việc gì," Oliver nói. Cậu vừa mang con ốc sên trả về tảng đá của nó.

Alice quay lại tảng đá của mình và ngắm khoảng đất chung quanh. Giữa sương mù, cô nhìn được chừng mười bước về mỗi phía, tức là $0{,}1$ theo cách đếm của cô Sevlumma. Ở rìa tầm mắt, hai số là thế này:

| Chỗ nào | Số thứ nhất | Số thứ hai |
|---|---|---|
| tại đây, $(1;\ 0{,}5)$ | $0{,}75$ | $1$ |
| mười bước về đông, $(1{,}1;\ 0{,}5)$ | $0{,}96$ | $1{,}1$ |
| mười bước về bắc, $(1;\ 0{,}6)$ | $0{,}64$ | $1{,}2$ |
| mười bước về tây, $(0{,}9;\ 0{,}5)$ | $0{,}56$ | $0{,}9$ |
| mười bước về nam, $(1;\ 0{,}4)$ | $0{,}84$ | $0{,}8$ |

Không cặp nào lặp lại. Hãy vẽ quanh tảng đá của Alice một vòng tròn chưa chạm tới cây cọc. Nếu bên trong có một cặp sinh đôi thì đoạn thẳng nối hai chỗ ấy cũng nằm bên trong, kéo theo cả cây cọc ở chính giữa đoạn. Nhưng cây cọc ở ngoài. Vậy trong vòng tròn này, không có hai chỗ nào chung hai số. Từ tảng đá của Alice đến cọc là $\sqrt{5/4}\approx1{,}118$, khoảng $112$ bước, và vòng tròn được phép rộng đến chừng ấy.

Thế là dòng phấn cũng có ích. Giả sử có người gọi vọng tới hai số, chỉ hơi khác $0{,}75$ và $1$, mà ta biết người ấy ở quanh tảng đá của Alice. Khi đó người ấy chỉ có thể đứng ở một chỗ duy nhất. Đường về từ hai số đến chỗ đứng, chỉ có giá trị quanh một tảng đá, gọi là **ánh xạ ngược địa phương**. Quanh tảng đá của Oliver có một đường về khác. Cũng hai số ấy, nhưng đường về này dẫn tới chỗ đối diện.

![Hình 2. Bên trái là các chỗ trên bãi đá, bên phải là hai số của chúng, vẽ thành một điểm. Ô vuông V quanh tảng đá của Alice và ô vuông −V quanh tảng đá của Oliver cùng đi tới mảnh cong W. Từ W có một đường về V và một đường khác về −V.](figs/02-vi.svg)

Tàu biển cũng gặp chuyện này. Thuyền trưởng biết tàu cách hai ngọn hải đăng bao xa thì vẽ được hai đường tròn trên hải đồ. Chúng cắt nhau tại hai điểm, nằm hai bên đường thẳng nối hai ngọn hải đăng. Thuyền trưởng chọn điểm nằm gần chỗ con tàu vừa đi qua lúc nãy.

## Bốn độ dốc tại một tảng đá

Đứng ngay tại tảng đá, không đi khắp bãi, ta biết được những gì? Hãy bước những bước nhỏ. Tại chỗ $(x;\ y)$, số thứ nhất $x^2-y^2$ có độ dốc $2x$ về phía đông và $-2y$ về phía bắc. Số thứ hai $2xy$ có độ dốc $2y$ và $2x$. Tại tảng đá của Alice, nơi $x=1$ và $y=\frac12$, đó là bốn số, và ta xếp chúng vào một bảng. Mỗi hàng dành cho một số ghi phấn, cột trái là phía đông, cột phải là phía bắc:

$$A=\begin{pmatrix}2&-1\\1&2\end{pmatrix}.$$

Đây là ma trận Jacobi của Chương 4, tại đây, ở tảng đá này. Bước một bước nhỏ, $h$ về đông và $k$ về bắc, thì hai số thay đổi chừng $2h-k$ và $h+2k$. Chẳng hạn đi mười bước về đông, bảng nói $0{,}2$ và $0{,}1$, còn thay đổi thật là $0{,}21$ và $0{,}1$.

Có bước nhỏ nào không làm đổi cả hai số không? Nếu có thì theo hàng đầu $k=2h$, và hàng thứ hai thành $5h=0$. Vậy $h$ và $k$ đều bằng $0$, tức là chưa hề bước. Ta còn lật ngược được cả bảng. Muốn hai số thay đổi $p$ và $q$ thì đi

$$h=\tfrac15(2p+q),\qquad k=\tfrac15(-p+2q).$$

Số $5$ là định thức $2\cdot2-(-1)\cdot1$, và ta chia được cho nó vì nó khác $0$.

![Hình 3. Một ô vuông cạnh mười bước ở tảng đá của Alice, và hình mà nó biến thành. Đường viền nét đứt là điều bảng độ dốc nói. Mảnh màu xanh bên phải là sự thật. Mảnh này có diện tích gấp chừng năm lần ô vuông.](figs/03-vi.svg)

Trên bãi đá của ta, mỗi tảng đá có một bảng khác, nên đường về này chỉ tốt cho những bước nhỏ. Nếu ở đâu hai số ghi phấn cũng là $2x-y$ và $x+2y$ thì nó đúng cho cả bãi.

Định thức còn cấm được một điều. Giả sử quanh một tảng đá có đường về, và đường về ấy cũng có độ dốc, xếp trong bảng $B$. Từ chỗ đứng ta đi tới hai số, rồi quay về. Thế là ta lại đứng ở chỗ cũ, và bảng của cả chuyến đi về là $I$, có hai hàng $(1;\ 0)$ và $(0;\ 1)$. Theo quy tắc đạo hàm của hàm hợp ở Chương 5, làm việc này xong mới làm việc kia thì hai bảng nhân với nhau, nên $BA=I$, và với định thức thì $\det B\cdot\det A=1$. Do đó $\det A$ không thể bằng $0$. Chỗ nào định thức bằng $0$, chỗ ấy không có đường về nào có độ dốc.

Còn khi định thức khác $0$ thì lúc nào cũng có đường về chứ? Có, miễn là các độ dốc thay đổi liên tục từ chỗ này sang chỗ khác. Ở đây ta tạm tin như thế, câu chuyện thứ ba của chương này sẽ nói lý do.

## Chẳng chỗ nào hỏng cả

Tại một chỗ bất kỳ trên bãi, bảng có hai hàng $(2x;\ -2y)$ và $(2y;\ 2x)$, định thức là $4(x^2+y^2)$. Nó chỉ bằng $0$ tại cây cọc. Vậy ở tảng đá nào cũng ổn, thế mà vẫn có con ốc sên trên tảng đá thứ hai.

Hãy đi quanh cọc trên đường tròn bán kính $1$, ngược chiều kim đồng hồ, vừa đi vừa đọc hai số:

| Đi được | Chỗ đứng | Hai số |
|---|---|---|
| lúc đầu | $(1;\ 0)$ | $(1;\ 0)$ |
| một phần tám vòng | $(0{,}71;\ 0{,}71)$ | $(0;\ 1)$ |
| một phần tư vòng | $(0;\ 1)$ | $(-1;\ 0)$ |
| ba phần tám vòng | $(-0{,}71;\ 0{,}71)$ | $(0;\ -1)$ |
| nửa vòng | $(-1;\ 0)$ | $(1;\ 0)$ |

![Hình 4. Bên trái: nửa vòng trên bãi đá, dừng ở năm chỗ. Bên phải: hai số của năm chỗ ấy. Chúng đã đi trọn một vòng.](figs/04-vi.svg)

Người đi nửa vòng thì hai số đi cả vòng. Chỉ nhìn một tảng đá thì không phát hiện được chuyện này, vì riêng từng tảng chẳng có gì sai.

Trên một con đường chỉ có tới và lui thì không thể như vậy. Nếu hàm một biến có độ dốc liên tục và không bao giờ bằng $0$, thì độ dốc ấy không đổi dấu được, vì muốn đổi dấu nó phải đi qua số $0$. Thế nên hàm chỉ lên mãi hoặc chỉ xuống mãi, không giá trị nào gặp lại lần thứ hai. Còn trên bãi đá, người ta đi vòng quanh cọc được.

## Nếp gấp, và một thoáng bằng phẳng

Tại cây cọc, định thức bằng $0$, và vòng tròn quanh cọc dù nhỏ đến đâu cũng chứa những cặp sinh đôi. Chuyện này có thể xảy ra dọc cả một đường. Hãy gấp một tờ giấy cho nửa trái úp lên nửa phải. Cứ coi tờ giấy ấy làm bằng cao su, và cho chỗ $(x;\ y)$ đi tới $(x^2;\ y)$. Phép bình phương tạo ra nếp gấp, đồng thời kéo giãn cao su, chỗ nhiều chỗ ít. Khi ấy $(0{,}1;\ y)$ và $(-0{,}1;\ y)$ cùng rơi vào $(0{,}01;\ y)$. Định thức là $2x$. Chỗ nào ở bên phải hay bên trái nếp gấp cũng có ánh xạ ngược địa phương. Còn quanh một điểm của nếp gấp, nơi $x=0$, sát đến mấy vẫn có cặp sinh đôi.

![Hình 5. Bên trái: tờ giấy lúc đầu. Bên phải: sau khi gấp. Hai đường màu cam chồng lên nhau, hai đường màu xanh cũng vậy. Chỉ đường nếp gấp là không có bạn.](figs/05-vi.svg)

Nhưng định thức bằng $0$ chưa hẳn là có cặp sinh đôi. Cho $(x;\ y)$ đi tới $(x^3;\ y)$. Hai số khác nhau không bao giờ có cùng lập phương, nên vẫn có đường về, đó là căn bậc ba. Định thức là $3x^2$, tại $x=0$ thì bằng $0$. Vậy ở đó có gì trục trặc?

| Từ lập phương | về đến $x$ | Xa gấp mấy lần |
|---|---|---|
| $0{,}001$ | $0{,}1$ | $100$ |
| $0{,}000001$ | $0{,}01$ | $10\,000$ |

Bước càng nhỏ, đường về càng dốc, dốc hơn mọi con số. Tại $0$ nó không có độ dốc, đúng như quy tắc hàm hợp đã báo trước.

![Hình 6. Bên trái: tại 0, lập phương bằng phẳng trong một thoáng. Bên phải: tại 0, đường về dựng đứng.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Bốn độ dốc tại một chỗ nói được điều gì, và không nói được điều gì.](figs/07-vi.svg)

::: {.verse}
**Bốn độ dốc**

| Bốn độ dốc dưới chân
| Chỉ biết tảng đá này.
| Nửa vòng bên kia cọc
| Có gì, chúng chẳng hay.
|
| Tính ra năm, yên trí:
| Quanh đây một đường về.
| Ra số 0, coi chừng:
| Sinh đôi nằm sát kề,
|
| Hoặc là vẫn về được
| Mà dốc dựng như tường.
| Chỗ nào hỏi chỗ ấy,
| Đừng nói chuyện mười phương.
:::

Về đến nhà gỗ, cô Sevlumma treo mũ lên đinh. Rồi cô trải tấm bản đồ của cả vùng lên sàn, chân đi tất, quỳ xuống bên cạnh, vì muốn ghi hai chữ "ốc sên" cạnh tảng đá của Oliver. Trên bản đồ, nhà gỗ là một ô vuông đen bé xíu. Alice đứng trong nhà gỗ, nhìn xuống tấm bản đồ, trên bản đồ có nhà gỗ, mà cô bé thì đang đứng trong nhà gỗ. Nếu bản đồ nằm ngay trên vùng đất mà nó vẽ, liệu có điểm nào của tờ giấy nằm đúng vào chỗ của mình không? Và nếu ai đó ném bản đồ xuống sàn xiêu vẹo, có còn điểm như thế không?

## Bí mật toán học

> **Ánh xạ ngược địa phương:** cho ánh xạ $\mathbf f$ từ một tập mở của $\mathbb R^n$ vào $\mathbb R^n$, có các đạo hàm riêng liên tục, và $\mathbf a$ là một điểm của tập ấy. $\mathbf f$ là **vi phôi địa phương** tại $\mathbf a$ nếu có tập mở $V$ với $\mathbf a\in V$ và tập mở $W$ với $\mathbf f(\mathbf a)\in W$, sao cho $\mathbf f$ là song ánh từ $V$ lên $W$ và đường về $\mathbf g\colon W\to V$ cũng có các đạo hàm riêng liên tục.
>
> **Điều kiện cần:** khi đó $\det D\mathbf f(\mathbf a)\ne0$ và $D\mathbf g(\mathbf f(\mathbf a))=D\mathbf f(\mathbf a)^{-1}$.
>
> **Chỉ quanh đây:** với $n\ge2$, dù định thức khác $0$ tại mọi điểm, $\mathbf f$ vẫn có thể cho hai điểm của tập ấy cùng một giá trị.
>
> **Trường hợp tuyến tính:** $\mathbf x\mapsto A\mathbf x$ có đường về trên cả $\mathbb R^n$ khi và chỉ khi $\det A\ne0$.

Tập mở là tập mà quanh mỗi điểm của nó có một hình tròn hay hình cầu nhỏ vẫn nằm trong tập. $D\mathbf f(\mathbf a)$ là bảng độ dốc tại điểm $\mathbf a$. Trên bãi đá, $\mathbf f(x,y)=(x^2-y^2;\ 2xy)$, điểm $\mathbf a$ là tảng đá của Alice, còn $V$ và $W$ là hai mảnh trong Hình 2. "Song ánh từ $V$ lên $W$" nghĩa là hai điểm khác nhau của $V$ luôn có giá trị khác nhau, và điểm nào của $W$ cũng là giá trị của một điểm trong $V$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cặp sinh đôi | Cái mũ và con ốc sên, ở giữa là cây cọc | Thấy rằng giá trị có thể quên mất chỗ đứng |
| Ánh xạ ngược địa phương | Vòng tròn quanh một tảng đá, chưa chạm tới cọc | Từ giá trị tìm về chỗ đứng, khi đã biết mình ở quãng nào |
| Định thức khác $0$ | Ô vuông nhỏ biến thành một mảnh vẫn còn diện tích | Kiểm tra một chỗ |
| Khác $0$ ở mọi chỗ | Đi nửa vòng mà hóa cả vòng | Không suy từ chỗ gần ra chỗ xa |
| Định thức bằng $0$ | Nếp gấp, và căn bậc ba dựng đứng | Biết rằng ở đây không có đường về nào có độ dốc |

## Thử nghĩ xem

1. Trên những tảng đá khác, cô Sevlumma ghi $x+y$ và $xy$. Tảng đá nào có hai số giống tảng $(1;\ 2)$? Định thức bằng $0$ ở những chỗ nào?
2. Tại một chỗ, bảng độ dốc có hai hàng $(1;\ 2)$ và $(3;\ 4)$, và ở đó có ánh xạ ngược địa phương có độ dốc. Bảng của nó là gì?
3. Cô Sevlumma muốn thêm một chữ cái lên mỗi tảng đá trên bãi, để không còn hai tảng nào giống nhau. Cô ghi E cho mọi tảng có $x>0$ và W cho mọi tảng có $x<0$. Những tảng nào còn rắc rối?

::: {.answers}
**Lời giải.** 1. Tảng $(2;\ 1)$, vì $x$ và $y$ đổi chỗ cho nhau được. Hai hàng là $(1;\ 1)$ và $(y;\ x)$, nên định thức là $x-y$, bằng $0$ trên đường thẳng $y=x$. Quanh một điểm của đường này, cặp sinh đôi $(x;\ y)$ và $(y;\ x)$ gần nhau đến đâu cũng có. 2. Ma trận nghịch đảo, với hai hàng $(-2;\ 1)$ và $(\frac32;\ -\frac12)$. 3. Những tảng có $x=0$, nằm đúng phía bắc hoặc đúng phía nam cây cọc. Những cặp sinh đôi như $(0;\ 1)$ và $(0;\ -1)$ không được chữ nào. Cô có thể ghi N và S cho chúng. Riêng cây cọc thì không rắc rối, vì không có chỗ nào khác sinh đôi với nó.
:::

## Ghi chú lịch sử

**Định thức mang tên người đến sau.** Định thức của bảng độ dốc được gọi là định thức Jacobi, theo tên Carl Gustav Jacob Jacobi. Ông không phải người đầu tiên. Nó đã có trong một bài báo của Cauchy năm 1815. Nhưng năm 1841, Jacobi viết hẳn một công trình dài về nó bằng tiếng Latinh, *De determinantibus functionalibus*. Trong đó, cùng nhiều điều khác, ông chỉ ra khi nào định thức bằng $0$ ở khắp nơi. Điều đó xảy ra khi và chỉ khi các hàm phụ thuộc nhau, tức là có một phương trình cố định ràng buộc các giá trị của chúng. Chẳng hạn $u=x+y$ và $v=(x+y)^2$ thì lúc nào cũng có $v=u^2$. Không phương trình nào ràng buộc hai số trên bãi đá của chúng ta, và định thức chỉ bằng $0$ tại cây cọc.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Carl Gustav Jacob Jacobi", MacTutor.*
