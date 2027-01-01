---
title: Gõ rồi lắng nghe
form: 2
quote: "Mười lần rồi tôi chỉ nói đúng một điều. Có khác là mỗi lần nói to hơn."
by: "Bức tường, sau cú gõ thứ mười"
---

Cuối một lối đi dài có một bức tường, trên tường có hai cái lỗ. Dưới lỗ bên trái ai đó viết chữ ĐẨY, dưới lỗ bên phải viết chữ ĐÁP. Người bị ho bảo rằng cỗ máy một triệu mặt số của mình nằm phía sau. Ở đây chẳng tháo ra được thứ gì. Đến nhìn cũng không nhìn thấy.

Alice xin xem tấm biển. Ông lắc đầu. Tấm biển một triệu hàng, một triệu cột thì có $10^{12}$ con số. Giả sử Oliver cứ mỗi giây viết một số, viết cả ngày lẫn đêm, cậu cũng cần hơn ba vạn năm. Nhưng gần như tất cả các số ấy đều là $0$. Mỗi đồng hồ đo sau tường chỉ nối với năm mặt số. Vậy mỗi lần đẩy, máy chỉ phải làm năm triệu phép nhân nhỏ, và việc ấy xong rất nhanh.

Tóm lại, bức tường biết trả lời: ta đưa vào một cú đẩy $\mathbf b$, và $A\mathbf b$ đi ra. Nó chỉ biết có thế. Liệu từ đó ta biết thêm được bao nhiêu điều?

![Hình 1. Những gì ta có: một bức tường biến cú đẩy thành câu đáp. Câu đáp lại có thể đẩy vào lần nữa.](figs/01-vi.svg)

## Ba cú gõ vào bức tường nhỏ

Cạnh bức tường lớn có một bức nhỏ để tập, chỉ có ba mặt số. Alice đẩy vào $(1;1;1)$ và nhận được $(1;2;3)$. Rồi sao nữa? Cô chẳng nghĩ ra cách nào hay hơn là đẩy luôn câu đáp vào. Bức tường trả lời $(1;4;9)$. Thêm một lần nữa thì ra $(1;8;27)$.

| Lần đẩy | Vào | Ra |
|---:|---|---|
| 1 | $(1;1;1)$ | $(1;2;3)$ |
| 2 | $(1;2;3)$ | $(1;4;9)$ |
| 3 | $(1;4;9)$ | $(1;8;27)$ |

Viết theo tấm biển $A$ mà không ai nhìn thấy, đó là các bộ số $\mathbf b$, $A\mathbf b$, $A^2\mathbf b$ và $A^3\mathbf b$. Có bốn bộ, mỗi bộ ba số. Trong không gian ba chiều, bốn vector không thể độc lập, điều này ta biết từ Chương 1. Vậy chậm nhất là bộ thứ tư phải là tổ hợp của các bộ trước. Alice gọi ba hệ số chưa biết là $x$, $y$ và $z$, lần lượt đứng trước $A^2\mathbf b$, $A\mathbf b$ và $\mathbf b$. Mỗi mặt số cho một phương trình: $x+y+z=1$, rồi $4x+2y+z=8$, rồi $9x+3y+z=27$. Lấy phương trình sau trừ phương trình trước thì còn $3x+y=7$ và $5x+y=19$. Vậy $x=6$, rồi $y=-11$ và $z=6$:

$$A^3\mathbf b=6\,A^2\mathbf b-11\,A\mathbf b+6\,\mathbf b.$$

Ba bộ thôi thì chưa lập được tổ hợp nào như thế. Giả sử $(1;4;9)$ là $x\,(1;2;3)+y\,(1;1;1)$ thì hai mặt số đầu đòi $x=3$, còn hai mặt số cuối đòi $x=5$.

Dồn tất cả về một vế thì được: đa thức $t^3-6t^2+11t-6$ đưa $\mathbf b$ về $0$. Đa thức này là $(t-1)(t-2)(t-3)$. Trong các đa thức làm một cú đẩy im bặt, đa thức có bậc nhỏ nhất gọi là **đa thức tối tiểu** của cú đẩy ấy, và ở Chương 5 ta đã thấy rằng mọi nghiệm của nó đều là trị riêng. Thế là Alice bảo người bị ho rằng cỗ máy nhỏ của ông có các trị riêng $1$, $2$ và $3$. Ông xem lại bản vẽ rồi gật đầu. Sau bức tường nhỏ, các mặt số không ảnh hưởng đến nhau, và máy nhân mặt số thứ nhất với $1$, mặt số thứ hai với $2$, mặt số thứ ba với $3$.

Tất cả những gì ta tới được nhờ $k$ bộ số đầu tiên kiểu này và các tổ hợp của chúng có một cái tên. Đó là **không gian Krylov** $\mathcal K_k(A,\mathbf b)$, gồm mọi tổ hợp của $\mathbf b,A\mathbf b,\dots,A^{k-1}\mathbf b$.

## Điều mà cú gõ không nghe thấy

Oliver đẩy $(1;1;0)$, vì cậu chỉ rảnh có hai ngón tay. Ra $(1;2;0)$, rồi $(1;4;0)$. Và ngay lúc ấy đã có $(1;4;0)=3\,(1;2;0)-2\,(1;1;0)$. Từ đó được đa thức $t^2-3t+2=(t-1)(t-2)$. Trị riêng $3$ thì không thấy tăm hơi. Cú đẩy không có phần nào theo phương thứ ba, nên dù cậu gõ bao nhiêu lần, bức tường cũng chẳng nói được gì về phương ấy.

Vậy cú gõ nói thật, nhưng có thể chưa nói hết. Nên bắt đầu bằng một cú đẩy có phần theo mọi vector riêng, mà một cú đẩy chọn ngẫu nhiên thì hầu như lúc nào cũng vậy.

## Lần thứ mười

Nếu ba cú gõ đã hay thì mười cú hẳn phải hay hơn. Oliver ghi câu đáp kín hết mẩu giấy này đến mẩu giấy khác rồi treo lên một sợi dây. Mẩu thứ mười ghi $(1;1024;59\,049)$. Vừa lúc ấy thì dây đứt.

Cậu định nhìn qua là xếp lại được. Nhưng những mẩu sau trông giống hệt nhau: mặt số thứ ba là một số rất lớn, các mặt số kia gần như không có gì. Lý do lại là phương pháp lũy thừa. Mỗi cú gõ nhân mặt số thứ ba với $3$, còn hai mặt số kia chỉ với $1$ và $2$, nên các phương đều ngả về cùng một phía. Chia mỗi mẩu cho số lớn nhất của nó thì mẩu thứ chín và mẩu thứ mười là

$$(0{,}00005;\,0{,}0260;\,1)\quad\text{và}\quad(0{,}00002;\,0{,}0173;\,1).$$

![Hình 2. Các câu đáp sau 0, 1, 2, 3 và 10 cú gõ. Mỗi câu đã chia cho số lớn nhất của nó, nên ta chỉ nhìn thấy phương.](figs/02-vi.svg)

Trên giấy thì đó vẫn là hai phương khác nhau. Nhưng hai mũi tên nằm sát nhau như thế làm thành một cơ sở tồi. Mỗi cú gõ sau lại đưa chúng sát nhau hơn, cho tới khi một cỗ máy làm tròn nhìn hai mũi tên mà chỉ thấy một.

::: {.verse}
**Mười lần gõ tường**

| Gõ tường một tiếng cỏn con,
| Một câu đáp lại nghe còn ngân nga.
| Lại đem tiếng ấy gõ qua,
| Tường đưa tiếng khác vọng ra, chín lần.
|
| Tiếng sau to gấp bội phần,
| Mà nghe vẫn một tiếng ngân lúc đầu.
| Điều quen gạch hết cho mau,
| Chút dư còn lại lần sau gõ tường.
:::

## Gạch đi điều đã biết

Cách hay hơn là dọn sạch từng câu đáp ngay, trước khi đẩy nó vào lại. Ta bỏ đi bóng của nó trên mọi mũi tên trước đó, như Gram và Schmidt ở Chương 10 của A1, rồi cho **phần dư** độ dài $1$. Như vậy, thứ được đẩy vào bao giờ cũng là một phương mới, vuông góc với mọi phương cũ.

Với bức tường nhỏ thì như sau. Bắt đầu từ $\mathbf q_1=(1;1;1)/\sqrt3$. Câu đáp là $(1;2;3)/\sqrt3$. Bóng của nó trên $\mathbf q_1$ là $2\,\mathbf q_1$, phần dư là $(-1;0;1)/\sqrt3$. Cho nó độ dài $1$ thì được $\mathbf q_2=(-1;0;1)/\sqrt2$. Vòng sau cho $\mathbf q_3=(1;-2;1)/\sqrt6$. Ba mũi tên này sinh ra đúng những không gian như trước, nhưng chúng đứng xa nhau hết mức mà các mũi tên có thể.

![Hình 3. Vòng đầu tiên, nhìn trong mặt phẳng của hai mũi tên. Câu đáp tách thành cái bóng trên mũi tên cũ và một phương mới. Mọi số ở đây đều đã nhân với √3.](figs/03-vi.svg)

Những con số bị bỏ ra không phải đồ bỏ đi. Ta ghi chúng vào một tấm biển nhỏ: cột $j$ chứa các bóng của câu đáp $A\mathbf q_j$ trên $\mathbf q_1,\mathbf q_2,\dots$, bên dưới là độ dài của phần dư. Với bức tường nhỏ, tấm biển ấy là

$$T=\begin{pmatrix}2&\sqrt{2/3}&0\\\sqrt{2/3}&2&\sqrt{1/3}\\0&\sqrt{1/3}&2\end{pmatrix}.$$

Đây chính là cỗ máy sau tường, nhìn từ chiếc ghế $\mathbf q_1,\mathbf q_2,\mathbf q_3$, nên nó cũng có các trị riêng $1$, $2$ và $3$. Nó lại có ngay dạng Hessenberg mà không cần tấm gương nào, vì câu đáp cho $\mathbf q_j$ chỉ cần thêm một phương mới. Cách gõ này là **phương pháp Arnoldi**.

Nếu $A$ đối xứng thì còn ít việc hơn nữa. Khi đó $\mathbf q_i\cdot A\mathbf q_j=A\mathbf q_i\cdot\mathbf q_j$. Mũi tên $A\mathbf q_i$ nằm trong không gian sinh bởi $i+1$ mũi tên đầu, nên hễ $i+1<j$ thì nó vuông góc với $\mathbf q_j$. Vậy mọi cái bóng đều bằng $0$, trừ bóng trên hai mũi tên cuối. Các mũi tên cũ hơn có thể quên đi, và khi mỗi mũi tên có một triệu số thì đỡ tốn chỗ biết bao. Đó là **phương pháp Lanczos**. Với một cỗ máy làm tròn, ta phải canh chừng các góc vuông, vì lâu dần chúng mất đi, và khi ấy có trị riêng hiện ra hai lần.

## Mười cú gõ cho một trăm lẻ hai mặt số

Không cần gõ đến cùng. Sau $k$ cú gõ, ta có một tấm biển nhỏ $k$ hàng. Các trị riêng của nó gọi là **giá trị Ritz**, và những vòng QR của truyện trước tìm ra chúng. Với bức tường nhỏ, giá trị đầu tiên là $2$. Sau hai cú gõ là $2-0{,}816$ và $2+0{,}816$. Sau ba cú là $1$, $2$ và $3$.

Để thấy chuyện này ở cỡ lớn hơn, Alice xin một bức tường có $102$ mặt số. Trị riêng của nó đã biết trước, nên so sánh được: một trăm trị riêng rải đều từ $0$ đến $2$, rồi thêm $2{,}5$ và $3$. Cú đẩy đặt số $1$ ở mọi mặt số.

| Số cú gõ | Giá trị Ritz lớn nhất | Giá trị lớn thứ nhì |
|---:|---:|---:|
| 2 | 1,758 | 0,491 |
| 4 | 2,873 | 1,707 |
| 6 | 2,989 | 2,227 |
| 8 | 2,9999 | 2,490 |
| 10 | 2,999999 | 2,4998 |

![Hình 4. Các giá trị Ritz sau 1 đến 20 cú gõ. Bên phải là các trị riêng thật của bức tường 102 mặt số. Hai trị riêng lớn nhất được tìm ra trước.](figs/04-vi.svg)

Mới mười cú gõ mà hai trị riêng lớn nhất đã lộ diện. Những trị riêng chen chúc giữa $0$ và $2$ thì còn đang trên đường. Vì sao những số lớn nhất lại ra trước? Ở Chương 13, mỗi mũi tên $\mathbf v$ dài $1$ có một độ cao là $\mathbf v\cdot A\mathbf v$, và với tấm biển đối xứng, độ cao lớn nhất chính là trị riêng lớn nhất. Còn giá trị Ritz lớn nhất là độ cao lớn nhất khi chỉ xét các mũi tên trong không gian Krylov. Vậy nó không bao giờ quá lớn, và khi không gian rộng ra thì nó chỉ có thể tăng. Mà trong không gian ấy có cả $A^{k-1}\mathbf b$, mũi tên của phương pháp lũy thừa. Vậy nó không bao giờ kém phương pháp lũy thừa, và thường thì tốt hơn nhiều. Với trị riêng nhỏ nhất cũng y như vậy, chỉ đổi chiều. Vì thế các trị riêng ở ngoài rìa hiện ra sớm, nhất là những số đứng riêng một mình.

## Xuống đáy bát

Người bị ho gãi đầu. Hay thì hay thật, nhưng ông vốn chỉ muốn giải một hệ, $A\mathbf x=\mathbf b$. Gõ tường có làm được việc ấy không?

Được, nếu $A$ đối xứng và mọi trị riêng của nó đều dương. Với một mặt số thì hệ chỉ là $ax=b$. Đường cong $\frac12ax^2-bx$ có độ dốc $ax-b$, nên điểm thấp nhất của nó là nghiệm. Với nhiều mặt số hơn, đường cong thành một cái bát đặt trên không gian của mọi $\mathbf x$. Độ cao của nó là $\frac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$. Độ dốc theo mặt số $i$ là số thứ $i$ của $A\mathbf x-\mathbf b$, và chỗ này cần $A$ đối xứng. Ở điểm thấp nhất thì không còn dốc, nên điểm ấy là nghiệm.

Ở bước $k$, ta đi tới điểm thấp nhất mà không gian Krylov $\mathcal K_k(A,\mathbf b)$ có. Lấy

$$A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\qquad\mathbf b=\begin{pmatrix}1\\2\end{pmatrix}.$$

Lúc đầu chỉ được đi dọc theo $\mathbf b$, tức là tới các điểm $s\,\mathbf b$. Ở đó độ cao là $10s^2-5s$, vì $\mathbf b\cdot A\mathbf b=20$ và $\mathbf b\cdot\mathbf b=5$. Nó thấp nhất khi $s=\frac14$, tức là ở điểm $(\frac14;\frac12)$. Sang bước thứ hai, không gian đã là cả mặt phẳng, nên bước này kết thúc ở điểm thấp nhất của tất cả, $(\frac1{11};\frac7{11})$. Đúng là $\frac4{11}+\frac7{11}=1$ và $\frac1{11}+\frac{21}{11}=2$.

![Hình 5. Cái bát nhìn từ trên xuống, với những đường cùng độ cao. Hai trục là hai mặt số của x. Hai bước dẫn đến điểm thấp nhất.](figs/05-vi.svg)

Đó là **phương pháp gradient liên hợp**. Mỗi bước cần một cú gõ, và cách này chỉ phải nhớ vài mũi tên. Nó đã quên các mũi tên cũ mà vẫn tìm đúng điểm thấp nhất của từng không gian Krylov, điều ấy ta tạm tin, phần chứng minh nằm ở tập C3. Trên giấy, chậm nhất sau $n$ bước là xong. Nhưng người bị ho chỉ cần thế này: chưa tới bước thứ $n$, kết quả đã đủ gần từ lâu rồi. Muốn thêm một chữ số thì cần chừng $\sqrt\kappa$ bước, trong đó $\kappa$ là số điều kiện ở Chương 13; điều này ta cũng tạm tin. Nếu $\kappa$ là $10\,000$ thì đó là khoảng một trăm cú gõ, và số mặt số chẳng hề xuất hiện.

Ông cầm xấp giấy ra về, vừa đi vừa ho ra chiều mãn nguyện. Bác Gilmirk nhìn bức tường một lúc. Gõ thế này thì phải đợi có câu đáp rồi mới đẩy tiếp được, bác nói. Hay là ta đẩy một lúc thật nhiều thứ, vớ được gì thì đẩy nấy? Trong túi Oliver đã có cái gì lách cách. Nếu để cho sự ngẫu nhiên đi gõ thì sẽ ra sao?

## Con đường đã đi

![Hình 6. Đường đi của truyện. Hàng trên nói về cách hỏi, hàng dưới nói về cách dùng các câu đáp.](figs/06-vi.svg)

Cỗ máy không nhìn thấy thì vẫn hỏi được. Hỏi bằng một cú đẩy, rồi hỏi bằng chính các câu đáp, ta biết những trị riêng mà cú đẩy đã chạm tới. Dọn sạch mỗi câu đáp trước cú gõ sau thì được một tấm biển nhỏ, và các trị riêng ngoài rìa hiện ra ở đó rất sớm.

::: {.verse}
**Điều bức tường giấu**

| Chẳng cần phá tường ra,
| Gõ thôi rồi lắng tiếng.
| Phương nào chưa chạm tới
| Thì tường đành ngậm miệng.
|
| Tiếng ngoài rìa ra trước,
| Tiếng ở giữa ra sau.
| Ai chỉ cần tiếng trước
| Thì khỏi phải đợi lâu.
:::

## Bí mật toán học

> **Không gian Krylov.** Với ma trận $A$ cỡ $n\times n$ và $\mathbf b\ne\mathbf 0$, đặt
>
> $$\mathcal K_k(A,\mathbf b)=\operatorname{span}\{\mathbf b,A\mathbf b,\dots,A^{k-1}\mathbf b\}.$$
>
> **Arnoldi.** Nếu mỗi mũi tên mới được làm cho vuông góc với các mũi tên trước và có độ dài $1$, thì $\mathbf q_1,\dots,\mathbf q_k$ là một cơ sở trực chuẩn của $\mathcal K_k(A,\mathbf b)$, chừng nào chưa có phần dư nào bằng không. Với $Q_k=(\mathbf q_1\cdots\mathbf q_k)$, ma trận
>
> $$H_k=Q_k^{\mathsf T}A\,Q_k$$
>
> là ma trận Hessenberg. Nếu phần dư tiếp theo bằng không thì mỗi trị riêng của $H_k$ là một trị riêng của $A$.
>
> **Lanczos.** Nếu $A$ đối xứng thì $H_k$ cũng đối xứng, và chỉ có số trên đường chéo cùng hai đường ngay cạnh nó. Khi $k$ tăng, trị riêng lớn nhất của nó không giảm, và không bao giờ vượt quá trị riêng lớn nhất của $A$.
>
> **Gradient liên hợp.** Nếu $A$ đối xứng với các trị riêng dương thì khi tính chính xác, phương pháp này tìm được điểm của $\mathcal K_k(A,\mathbf b)$ mà ở đó $\frac12\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$ nhỏ nhất. Với một $k\le n$ nào đó, điểm ấy là nghiệm của $A\mathbf x=\mathbf b$.

Chữ span nghĩa là mọi tổ hợp của các mũi tên trong ngoặc. Ma trận $Q_k$ có $n$ hàng mà chỉ có $k$ cột, nên $H_k$ là một tấm biển vuông nhỏ. Các trị riêng của nó là các giá trị Ritz. Tấm biển $T$ trong truyện là $H_3$ của bức tường nhỏ. Phần dư bằng không là tin vui: khi ấy không gian đã chứa mọi thứ mà cú đẩy này tới được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathbf b,A\mathbf b,A^2\mathbf b,\dots$ | Câu đáp lại được đẩy vào | Hỏi một cỗ máy không nhìn thấy |
| Không gian Krylov | Mọi nơi một cú đẩy tới được | Biết các câu đáp nói được đến đâu |
| Arnoldi, Lanczos | Gạch đi điều đã biết | Giữ cho các mũi tên xa nhau |
| Giá trị Ritz | Mười cú gõ cho $102$ mặt số | Tìm sớm các trị riêng ngoài rìa |
| Gradient liên hợp | Hai bước xuống đáy bát | Giải một hệ lớn |

Ai tính hơi nóng trong một khối động cơ hay luồng khí quanh một cánh máy bay cũng gặp những tấm biển hàng triệu hàng. Ở đó người ta gõ.

## Thử nghĩ xem

1. Một bức tường đáp lại cú đẩy $(1;1)$ bằng $(3;1)$, và đáp lại $(3;1)$ bằng $(7;3)$. Hãy tìm tổ hợp $(7;3)=p\,(3;1)+q\,(1;1)$, rồi từ đó tìm hai trị riêng.
2. Một cỗ máy bốn mặt số dời mỗi bộ số sang bên một chỗ: $(a;b;c;d)$ thành $(0;a;b;c)$. Từ cú đẩy $(1;0;0;0)$ ta tới được những đâu, và từ $(0;0;1;0)$ thì sao?
3. Có người đẩy một cú, và câu đáp đúng bằng $5$ lần cú đẩy ấy. Người ấy biết được gì rồi, và cứ gõ tiếp như thế thì không biết được gì?

::: {.answers}
**Lời giải.** 1. Từ $3p+q=7$ và $p+q=3$ ta được $p=2$ và $q=1$. Đa thức là $t^2-2t-1$, và hai trị riêng là $1+\sqrt2$ và $1-\sqrt2$. 2. Từ $(1;0;0;0)$ ta lần lượt có cả bốn phương, tức là cả không gian. Từ $(0;0;1;0)$ ta chỉ tới được phương thứ ba và thứ tư, sau đó câu đáp bằng không. 3. Cú đẩy là một vector riêng với trị riêng $5$. Không gian Krylov chỉ có một phương, và mọi câu đáp sau đó đều là bội của chính cú đẩy ấy. Muốn biết thêm thì phải đẩy cú khác.
:::

## Ghi chú lịch sử

**Người kỹ sư và những con tàu.** Aleksei Krylov dạy gần năm mươi năm ở Học viện Hàng hải tại Saint Petersburg, và nhiều người đóng tàu là học trò của ông. Năm 1931 ông tìm ra một cách mới để lập phương trình có nghiệm cho biết một hệ cơ học dao động nhanh đến mức nào. Các không gian trong truyện này mang tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, Aleksei Nikolaevich Krylov, MacTutor History of Mathematics, University of St Andrews.*

**Hai lần tìm ra.** Magnus Hestenes ở Los Angeles và Eduard Stiefel ở Zürich mỗi người tự tìm ra phương pháp gradient liên hợp. Tháng 12 năm 1952, hai ông công bố chung. Ngay đầu bài báo đã viết rằng phương pháp cho nghiệm sau $n$ bước.

*Nguồn: M. R. Hestenes và E. Stiefel, Methods of Conjugate Gradients for Solving Linear Systems, Journal of Research of the National Bureau of Standards 49 (1952).*
