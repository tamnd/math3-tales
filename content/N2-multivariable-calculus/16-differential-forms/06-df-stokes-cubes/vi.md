---
title: Khối lập phương và các mặt
form: 2
quote: "Tôi ký, anh ấy ký, rồi cả hai cùng gạch đi. Văn phòng chúng tôi chưa có buổi chiều nào vui đến thế."
by: "Nhân viên phòng nhận hàng trả lại"
---

Chỉ vì một viên đường mà phải viết sáu tờ biên nhận.

Đó là viên đường cuối cùng trong nhà gỗ, nó có tên trong danh sách của bà Sevlumma, và thứ gì có tên trong danh sách thì phải ký nhận, từng mặt một. Oliver chỉ muốn uống trà. Cậu đặt viên đường lên chiếc đĩa nhỏ, lấy sáu mẩu giấy và thở dài.

Alice ngắm viên đường từ mọi phía. Câu trên mảnh nhãn nói: thứ mà cỗ máy làm ra từ một dạng, cộng trên phía trong, bằng chính dạng ấy cộng trên biên. Đến giờ hai bạn đã thấy câu ấy trong bốn ví dụ và tin nó. Làm sao chứng tỏ nó đúng cho *mọi* dạng? Và một khối lập phương có đủ không, khi trên núi hầu như chẳng có gì là khối lập phương?

## Trước hết là hình vuông phẳng

Ta bắt đầu với hình vuông, trong đó $x$ và $y$ chạy từ 0 đến 1. Ở đó một dạng chờ một bước gồm hai mẩu, một mẩu có $dy$ và một mẩu có $dx$. Alice xét từng mẩu. Trước hết là $\omega=x^2y\,dy$, cỗ máy cho $d\omega=2xy\,dx\wedge dy$.

Cô kẻ một hàng ngang qua hình vuông ở độ cao $y$ rồi cộng dọc theo hàng, từ $x=0$ đến $x=1$. Thứ được cộng là một độ dốc, độ dốc của $x^2y$ theo hướng $x$. Theo định lý của tập N1, cả hàng chỉ còn lại cuối trừ đầu, $1\cdot y-0\cdot y=y$. Mọi thứ ở giữa hàng đều mất. Tất cả các hàng cộng lại cho $\int_0^1y\,dy=\frac12$.

Giờ đến biên. Đầu phải của các hàng nằm trên cạnh phải, cạnh được đi từ dưới lên. Ở đó $x=1$, và $x^2y\,dy$ cho $\int_0^1y\,dy=\frac12$. Trên cạnh trái $x=0$, nó cho 0. Ở cạnh dưới và cạnh trên ta đi theo hướng $x$, nên $dy$ không có gì để ăn. Vậy biên cũng cho $\frac12$.

Ở đây hàng nào cũng bắt đầu bằng 0, nên có một số hạng bị che mất. Vì vậy ta làm lại với một hàm $f$ bất kỳ thay cho $x^2y$. Từ $f\,dy$ cỗ máy làm ra $f_x\,dx\wedge dy$, và hàng ở độ cao $y$ để lại

$$\int_0^1f_x(x;y)\,dx=f(1;y)-f(0;y).$$

Cộng tất cả các hàng, ta còn lại hai số:

$$\int_0^1f(1;y)\,dy-\int_0^1f(0;y)\,dy.$$

Số thứ nhất là dạng ấy trên cạnh phải, đi từ dưới lên. Số thứ hai, kèm dấu trừ, là dạng ấy trên cạnh trái, đi từ trên xuống. Thế là đủ cả biên, mà ta chẳng đòi hỏi gì ở $f$ ngoài một độ dốc liên tục.

![Hình 1. Mỗi hàng chỉ để lại hai đầu của nó. Mọi đầu phải gộp lại thành cạnh phải, mọi đầu trái gộp lại thành cạnh trái.](figs/01-vi.svg)

Mẩu có $dx$ làm việc với các cột thay cho các hàng, và còn lại cạnh dưới với cạnh trên. Ở đó cỗ máy sinh ra dấu trừ, vì $dy\wedge dx=-dx\wedge dy$. Trên biên cũng có đúng dấu trừ ấy, vì cạnh trên được đi ngược chiều.

| Dạng | Cỗ máy cho | Phía trong | Các cạnh có đóng góp | Biên |
|---|---|---:|---|---:|
| $x^2y\,dy$ | $2xy\,dx\wedge dy$ | $\frac12$ | phải và trái | $\frac12-0$ |
| $xy^2\,dx$ | $-2xy\,dx\wedge dy$ | $-\frac12$ | dưới và trên | $0-\frac12$ |

Mọi dạng trên hình vuông là tổng của hai mẩu như thế, và hai vế của câu trên nhãn đều cộng được theo từng mẩu. Thế là xong phần hình vuông.

## Rồi đến viên đường

Khối lập phương có ba cặp mặt, và một dạng chờ hai bước có ba mẩu, mỗi cặp mặt một mẩu. Alice lấy $x^2y\,dy\wedge dz$. Cỗ máy đặt $dx$ lên trước: $2xy\,dx\wedge dy\wedge dz$. Thay cho một hàng, giờ cô hình dung một que đường mảnh xuyên qua viên đường theo hướng $x$. Mỗi que chỉ còn lại đầu trước trừ đầu sau, và đó lại là $y$. Cộng mọi que, ta được mặt $x=1$ với dấu cộng và mặt $x=0$ với dấu trừ, $\frac12-0$. Trên bốn mặt kia thì $y$ hoặc $z$ đứng yên, nên $dy\wedge dz$ cho 0.

"Vậy lúc nào cũng chỉ một cặp mặt làm việc," Alice nói, "còn bốn mặt kia ngồi xem."

Giáo sư Abel gật đầu, mắt vẫn nhìn tách trà. "Thay $x^2y$ bằng $f$ thì mỗi que để lại $f$ tại $x=1$ trừ $f$ tại $x=0$," ông nói, "y như trên hình vuông."

Các dấu thì phải cẩn thận. Vỏ của viên đường được tính theo chiều hướng ra ngoài. Nhưng trên mỗi mặt, một dạng đọc hai chữ còn lại theo thứ tự bảng chữ cái, và theo quy tắc bàn tay phải, thứ tự ấy có mũi tên riêng của nó.

| Mặt | Hai chữ còn lại | Mũi tên của chúng chỉ về | Ra ngoài là về | Dấu |
|---|---|---|---|---:|
| $x=1$ | $y,z$ | phía $x$ lớn hơn | phía $x$ lớn hơn | $+$ |
| $y=1$ | $x,z$ | phía $y$ nhỏ hơn | phía $y$ lớn hơn | $-$ |
| $z=1$ | $x,y$ | phía $z$ lớn hơn | phía $z$ lớn hơn | $+$ |

Hãy nhìn dòng giữa. Trong vòng $x,y,z,x$, sau chữ $z$ là chữ $x$. Vậy thứ tự $z,x$ mới chỉ về phía $y$ lớn hơn, còn thứ tự $x,z$ chỉ ngược lại, vào trong viên đường. Ở mặt này, một dạng viết bằng $dx\wedge dz$ đếm những gì đi vào. Dấu trừ chỉ để sửa lại thứ tự của hai chữ. Trên các mặt $x=0$, $y=0$ và $z=0$, mũi tên vẫn thế, nhưng ra ngoài lại là hướng ngược lại. Vì vậy ở đó dấu nào cũng đảo lại.

![Hình 2. Bên trái là ba mặt phía trước. Bên phải, ba mặt ấy được nhấc đi, và ta nhìn thấy mặt trong của ba mặt phía sau.](figs/02-vi.svg)

Nếu đánh số các hướng là $i=1,2,3$ và viết $a$ cho số 0 hoặc 1 của mặt thì dấu ấy là $(-1)^{i+a}$. Cỗ máy cũng chứa đúng những dấu này. Từ $f\,dx\wedge dz$ nó làm ra $f_y\,dy\wedge dx\wedge dz$. Muốn đưa $dy$ về chỗ của nó, ta phải cho nó vượt qua $dx$, và việc ấy sinh ra dấu trừ. Với bốn hướng, mọi việc cứ thế tiếp tục.

::: {.verse}
**Một que đường**

| Cắt que đường thật nhỏ,
| Dài suốt trước ra sau.
| Khúc giữa tan đâu mất,
| Chỉ còn lại hai đầu.
|
| Nghìn đầu que phía trước
| Xếp lại thành một bên,
| Nghìn đầu kia một mặt,
| Vụn đường rơi trên nền.
:::

## Khi mặt đất bị uốn cong

Giờ là một mảnh sườn núi chẳng hề là hình vuông. Ánh xạ $c(s;t)=(s;\,t;\,st)$ đặt một hình vuông phẳng vào không gian sao cho một góc được nâng lên 1. Một ánh xạ như thế từ một hình vuông hay một khối lập phương được gọi là **khối lập phương kỳ dị**, vì hình nó vẽ ra không nhất thiết giống khối lập phương. Dạng được chọn là $z\,dx$.

Không phải chứng minh thêm gì mới. Ở Truyện 16.5 hai bạn đã học cách mang một dạng về tờ giấy, và trên giấy nó là $st\,ds$. Trên giấy cỗ máy làm việc y như ngoài kia, và cho $s\,dt\wedge ds=-s\,ds\wedge dt$. Phía trong, kết quả là $-\frac12$. Trên biên chỉ cạnh trên $t=1$ có đóng góp, cạnh ấy được đi ngược, và nó cho $-\int_0^1s\,ds=-\frac12$. Vậy với một mảnh cong, câu trên nhãn được mang về nhà, chứng minh trên giấy phẳng, và đúng ở ngoài kia.

![Hình 3. Mảnh cong với bốn cạnh biên. Với z dx chỉ cạnh phía sau có đóng góp, và cạnh ấy được đi từ phải sang trái.](figs/03-vi.svg)

Ánh xạ còn được phép ép bẹp một phần nào đó. Hãy lấy cái khay của truyện trước với $0\le r\le1$ và $0\le\theta\le2\pi$. Ngoài kia nó cho một đĩa tròn, nhưng khay lại có bốn cạnh. Hai cạnh $\theta=0$ và $\theta=2\pi$ rơi vào cùng một nan hoa, một lần đi ra và một lần đi vào, nên chúng triệt tiêu nhau. Cạnh $r=0$ bị ép vào điểm giữa, ở đó không còn bước nào. Cạnh $r=1$ là đường tròn.

![Hình 4. Bốn cạnh của khay và nơi chúng đến: một cạnh thành đường tròn, hai cạnh triệt tiêu trên một nan hoa, một cạnh thành một điểm.](figs/04-vi.svg)

Có một điều kiện rất dễ bỏ sót: dạng phải có mặt trên *cả* mảnh. Ở Truyện 16.2, dạng $-y\,dx+x\,dy$ cho $2\pi$ khi đi một vòng quanh đường tròn đơn vị. Hãy chia nó cho $x^2+y^2$. Trên đường tròn không có gì thay đổi, nhưng tại mọi chỗ ngoài điểm giữa, giờ cỗ máy cho 0, giống như dòng xoáy quanh cây cột ở Chương 13 có độ xoáy bằng 0. Vậy phía trong cho 0 mà biên cho $2\pi$ chăng? Không phải, vì ở điểm giữa ta sẽ phải chia cho 0, và ở đó không có dạng nào cả. Với chiếc đĩa này, câu trên nhãn không nói gì hết.

Vật lớn thì ghép từ nhiều mảnh. Ở chỗ hai mảnh giáp nhau, cạnh chung được đi mỗi chiều một lần nên mất đi, như với các luống rau ở Chương 13. Mọi mảnh đất trơn đều cắt được thành những khối như thế, điều này ta tạm tin. Lý do nằm ở tập G4 về đa tạp.

## Mười hai cạnh, hai mươi bốn biên nhận

Trong lúc đó Oliver đã chán ký. Trên mẩu giấy của mỗi mặt, phải đi một vòng theo bốn cạnh của mặt ấy, ngược chiều kim đồng hồ khi nhìn từ ngoài vào, và ghi từng cạnh kèm theo chiều đi. Sáu mẩu giấy thành 24 dòng.

"Nhưng viên đường chỉ có mười hai cạnh," cậu nói. "Tớ đang ghi mỗi cạnh hai lần."

Alice xếp các mẩu giấy cạnh nhau. Cạnh nào cũng có mặt trên hai mẩu, và hai mũi tên ngược chiều nhau. Đó không phải là chuyện tình cờ của riêng viên đường này. Hãy lấy cạnh có $x=1$ và $y=1$. Có hai mặt dẫn tới đó.

Qua mặt $x=1$, mang dấu cộng, thì còn lại hai chữ $y,z$. Lúc này $y$ đứng thứ nhất, và đầu 1 của nó mang dấu cộng: gộp lại là cộng. Qua mặt $y=1$, mang dấu trừ, thì còn lại $x,z$. Ở đây $x$ đứng thứ nhất, và đầu 1 của nó mang dấu cộng: gộp lại là trừ.

Vì sao hai lối lại khác nhau? Trong viên đường, $y$ là chữ thứ hai. Cố định $x$ trước thì $x$ rời hàng, $y$ dồn lên một bậc thành chữ thứ nhất, nên dấu đổi. Còn $x$ vốn là chữ thứ nhất, có $y$ hay không thì nó vẫn đứng đầu. Trong hai chữ, lúc nào cũng chỉ chữ đứng sau phải dồn lên, nên hai lối luôn cho hai dấu ngược nhau.

![Hình 5. Sáu mẩu giấy trải phẳng. Mỗi số từ 1 đến 12 có mặt trên hai mẩu. Mũi tên cam chạy về phía x, y hoặc z lớn hơn, mũi tên xanh chạy về phía nhỏ hơn, và cạnh nào cũng có một cam, một xanh.](figs/05-vi.svg)

| Vật | Biên gồm | Biên của chúng, tính riêng từng phần | Đếm mỗi thứ một lần | Còn lại |
|---|---:|---:|---:|---:|
| hình vuông | 4 cạnh | 8 góc | 4 | 0 |
| khối lập phương | 6 mặt | 24 cạnh | 12 | 0 |

Vậy $\partial\partial$ của một khối lập phương là rỗng. Ở Truyện 16.1 ta thấy điều này với các góc, còn ở đây với các cạnh. Nhờ nó ta có thêm một cách giải thích vì sao xay hai lần thì không còn gì. Trên mỗi khối lập phương, dù nhỏ đến đâu, $dd\omega$ cộng ở phía trong là $d\omega$ cộng trên vỏ, và đó là $\omega$ cộng trên biên của vỏ, tức là trên chỗ trống. Thứ gì cho 0 trên mọi khối nhỏ thì bằng 0 ở mọi nơi, miễn là nó liên tục.

Oliver gạch 24 dòng theo từng cặp rồi nộp một tờ giấy trắng. Bà Sevlumma kiểm tra, thấy đúng, và đóng dấu. Rồi bà muốn xem viên đường. Nó đã nằm trong tách trà của cậu từ mẩu giấy thứ hai.

## Con đường đã đi

![Hình 6. Từ một hàng trong hình vuông đến câu cho những vật cong.](figs/06-vi.svg)

Bà ghi "đã dùng cho một chứng minh" vào danh sách. Trên tờ giấy trắng, Alice viết:

::: {.verse}
**Biên nhận hai bản**

| Sáu tờ mỗi mặt một vòng,
| Cạnh nào cũng được hai dòng ngược nhau.
| Gạch từng cặp một trước sau,
| Còn nguyên giấy trắng, chẳng đâu sót gì.
|
| Uốn cong, ép bẹp, sá chi,
| Ghép thêm mảnh nữa, gạch đi cạnh liền.
| Riêng vùng đất phải còn nguyên,
| Thiếu đi một chấm là phiền lắm thay.
:::

Giờ câu trên mảnh nhãn đã được chứng minh cho các khối lập phương và cho mọi thứ ghép từ chúng. Trong nhà gỗ chỉ còn một câu hỏi, và nó đến từ cối xay. Thứ gì từ cối ra mà bỏ vào lần nữa thì cho 0. Điều ấy chắc chắn. Nhưng trên giấy của Alice có một dạng cho 0, và chưa ai nói cho cô biết nó từ đâu đến. Có phải nó nhất định từ cối xay mà ra không?

## Bí mật toán học

> **Khối lập phương kỳ dị**, gọi tắt là **$k$-khối kỳ dị:** một ánh xạ trơn $c:[0;1]^k\to U\subseteq\mathbb R^n$. Ta cộng một $k$-dạng trên nó bằng $\displaystyle\int_c\omega=\int_{[0;1]^k}c^*\omega$.
>
> **Mặt:** $c_{(i;a)}$ là $c$ với số $a$, bằng 0 hoặc 1, đặt ở chỗ thứ $i$.
>
> **Biên:** $\displaystyle\partial c=\sum_{i=1}^k\ \sum_{a=0,1}(-1)^{i+a}\,c_{(i;a)}$, và $\partial(\partial c)=0$.
>
> **Định lý Stokes cho khối lập phương:** nếu $\omega$ là một $(k-1)$-dạng trên $U$ có các đạo hàm riêng liên tục và $c$ là một $k$-khối kỳ dị trong $U$ thì
> $$\int_cd\omega=\int_{\partial c}\omega.$$

Ở đây $U$ là một tập mở, và trơn nghĩa là ánh xạ có đạo hàm mọi cấp, kể cả ở biên của khối. Biên là một tổng theo nghĩa một danh sách: mỗi mặt có tên trong đó kèm theo dấu của nó, và các số của các mặt được cộng với những dấu này. Một danh sách các khối với những số nguyên đứng trước như thế gọi là một **xích**. Với $k=1$, mặt có $a=1$ là điểm cuối của con đường, mặt có $a=0$ là điểm đầu, và định lý là phép tính độ cao leo được ở Chương 12. Với $k=2$ trong mặt phẳng, đó là định lý Green cho một miền là ảnh của hình vuông; với $k=2$ trong không gian, đó là định lý Stokes cho một mặt như thế; với $k=3$ trong không gian, đó là định lý Gauss cho ảnh của khối lập phương. Những miền khác thì ghép lại thành xích.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi lần một cặp mặt | Que đường có hai đầu | Chứng minh câu trên nhãn cho khối phẳng |
| Dấu của một mặt | $(-1)^{i+a}$ trên sáu mẩu giấy | Tính vỏ theo chiều ra ngoài |
| Khối lập phương kỳ dị | Hình vuông uốn theo sườn núi | Mang chứng minh đến những vật cong |
| Xích | Các mảnh mất cạnh chung | Ghép những vật lớn |
| $\partial\partial c=0$ | Mười hai cạnh, mỗi cạnh hai mũi tên | Giải thích $dd\omega=0$ |
| Cả mảnh | Cây cột ở giữa chiếc đĩa | Tìm lỗ thủng trước đã |

## Thử nghĩ xem

1. Hãy thử câu trên nhãn cho hình vuông phẳng với $\omega=x\,dy$. Cạnh nào có đóng góp?
2. Lấy viên đường và $\omega=z\,dx\wedge dy$. Phía trong có gì, mặt nào có đóng góp, và với dấu nào?
3. Ánh xạ $c(s;t)=(s;\,t;\,s^2)$ uốn hình vuông lên như một máng nước. Hãy cộng $y\,dz$ trên biên của nó.
4. Mặt $y=1$ và mặt $z=1$ có một cạnh chung. Đi theo mỗi lối, cạnh ấy mang dấu gì?

::: {.answers}
**Lời giải.** 1. Phía trong, $dx\wedge dy$ cho diện tích 1. Cạnh phải cho $\int_0^1 1\,dy=1$, các cạnh khác cho 0. 2. Cỗ máy cho $dz\wedge dx\wedge dy=dx\wedge dy\wedge dz$, vì $dz$ vượt qua hai chữ khác, nên phía trong cho 1. Mặt $z=1$ có đóng góp, mang dấu cộng, và cho 1. 3. Trên giấy dạng ấy là $t\cdot2s\,ds$. Chỉ cạnh $t=1$ có đóng góp, được đi ngược, và cho $-1$. Phía trong, $2s\,dt\wedge ds=-2s\,ds\wedge dt$ cũng cho $-1$. 4. Qua mặt $y=1$, mang dấu trừ, thì $z$ là hướng thứ hai còn lại, và đầu 1 của nó mang dấu $(-1)^{2+1}=-1$: tất cả là cộng. Qua mặt $z=1$, mang dấu cộng, thì $y$ là hướng thứ hai, và đầu 1 của nó mang dấu trừ: tất cả là trừ.
:::

## Ghi chú lịch sử

**Một hàm ăn đường cong.** Năm 1889, Vito Volterra viết mấy bài ngắn cho viện hàn lâm Accademia dei Lincei ở Roma về các "hàm của đường": bỏ vào cả một đường cong, lấy ra một số. Ông chú ý tới những hàm có tính chất sau: ghép hai mặt kín chung nhau một mảnh thì con số của mặt mới bằng tổng hai con số cũ. Chỉ từ quy tắc ấy ông đi tới cái mà ta gọi là dạng vi phân, tới cỗ máy $d$ và tới câu trên mảnh nhãn. Năm 1931 ông từ chối lời thề trung thành mà chính quyền phát xít đòi hỏi ở mọi người làm việc cho nhà nước, và bị mất chức. Ông qua đời ở Roma năm 1940.

*Nguồn: H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), trang 522 đến 530.*
