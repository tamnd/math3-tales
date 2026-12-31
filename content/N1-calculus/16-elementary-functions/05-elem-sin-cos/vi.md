---
title: Lên xuống, trái phải
form: 2
quote: "Tôi đi vòng cái hồ này nhiều đến nỗi người chỉ còn một nửa."
by: "Bánh xà phòng"
---

Hai bể nước sau bức tường đã cãi nhau sáu mươi năm nay, và cãi rất đúng luật.

Hai bể đứng cạnh nhau trong bóng tối, bể 3 sau vòi thứ ba, bể 4 sau vòi thứ tư, nối với nhau bằng một sợi xích và một cái ống cong queo. Trên mỗi bể có một vạch đỏ ở ngang lưng chừng. Bác thợ ống nước đo mọi thứ từ vạch ấy: mức 0,5 là cao hơn vạch nửa mét, mức −0,5 là thấp hơn vạch nửa mét. Rồi bác ghi lại luật cãi nhau.

*Mức nước bể 3 bằng bao nhiêu thì mỗi phút bể 4 dâng lên bấy nhiêu mét. Mức nước bể 4 bằng bao nhiêu thì mỗi phút bể 3 tụt xuống bấy nhiêu mét.* Mức mà âm thì mọi thứ đảo lại: khi bể 3 ở dưới vạch thì bể 4 tụt, còn khi bể 4 ở dưới vạch thì bể 3 dâng.

Vậy bể 3 nuôi bể 4, còn bể 4 lại rút nước của bể 3. Lúc đầu, bể 3 cao hơn vạch một mét, bể 4 ngang đúng vạch. Sau $x$ phút thì mức nước ở hai bể là bao nhiêu?

![Hình 1. Hai bể lúc đầu và một phút sau. Mũi tên cho biết mức nước đang thay đổi thế nào.](figs/01-vi.svg)

## Ai trả cho ai

Với vòi thứ nhất, ta đã tính xem mỗi ống đem về bao nhiêu và đòi thêm bao nhiêu. Ở đây cũng làm được như thế. Chỉ có điều hai bể thay nhau đòi nợ.

Lúc đầu bể 3 có 1. Vậy bể 4 mỗi phút dâng 1 mét, sau $x$ phút được $x$. Giờ bể 3 phải trả cho $x$ này: bể 3 tụt với tốc độ $x$, thành ra hụt $\frac{x^2}2$. Nhưng bể 3 mà hụt thì bể 4 dâng chậm lại, và thiếu mất $\frac{x^3}{6}$. Vì bể 4 thiếu nên bể 3 tụt chậm hơn, và được trả lại $\frac{x^4}{24}$. Cứ thế mà tiếp.

Đây lại là những cái ống của vòi thứ nhất, $\frac{x^n}{n!}$. Ống số chẵn về bể 3, ống số lẻ về bể 4, còn dấu thì đi từng cặp: hai cộng, hai trừ.

![Hình 2. Các ống của vòi thứ nhất, chia cho hai bể. Mỗi ống trả cho ống đứng trước.](figs/02-vi.svg)

$$
\begin{aligned}
\cos x&=1-\frac{x^2}{2}+\frac{x^4}{24}-\frac{x^6}{720}+\cdots\\
\sin x&=x-\frac{x^3}{6}+\frac{x^5}{120}-\frac{x^7}{5040}+\cdots
\end{aligned}
$$

Mức nước bể 3 gọi là **cosin** của $x$, mức nước bể 4 gọi là **sin** của $x$. Cả hai chuỗi đều có tổng với mọi $x$, vì nếu bỏ các dấu trừ thì đó là những phần của tổng ở vòi thứ nhất, mà tổng ấy là hữu hạn (Chương 4). Cả hai đều theo đúng luật cãi nhau, vì Chương 15 cho phép lấy đạo hàm từng số hạng:

$$
\sin' x=\cos x,\qquad \cos' x=-\sin x .
$$

Alice đã biết hai cái tên này từ hồi học ở trường. Ở đó chúng đi với một tam giác và một góc. Ở đây không có tam giác, cũng không có góc, chỉ có cái đồng hồ, và $x$ là số phút. Cặp sin và cosin này có đúng là sin và cosin ở trường hay không thì tạm thời để ngỏ. Ta không dùng điều gì về chúng ngoài hai chuỗi ở trên. Nhưng dùng chúng vào việc gì thì đã thấy được rồi: chúng mô tả mọi thứ đi qua đi lại theo luật như thế, chẳng hạn quả nặng treo lò xo, dây đàn đang rung, hay dòng điện trong nhà.

Sau một phút, chỉ cần ba ống là đã thấy bể 3 gần đúng chỗ: $1-0{,}5+0{,}0417$ là 0,5417, còn mức thật là 0,5403.

## Một bánh xà phòng

Không ai nhìn được hai bể cùng một lúc. Vì vậy bác thợ nối hai thanh sắt từ hai bể đến một cục nam châm nằm dưới đáy cái hồ tròn giữa phòng. Bể 3 đẩy nam châm sang phải, sang trái: mức 0,5 thì nam châm ở bên phải lỗ thoát nước nửa mét, mức −0,5 thì ở bên trái nửa mét. Bể 4 cũng đẩy như thế nhưng theo hướng lên, xuống, nhìn trên bản vẽ cái hồ của bác. Trong lớp nước nông phía trên, một bánh xà phòng có găm cái đinh trôi theo nam châm. Lỗ thoát nước nằm chính giữa, ở đó cả hai mức đều bằng 0.

Bác thợ và Alice mở vòi. Bánh xà phòng xuất phát cách lỗ thoát nước một mét về bên phải, rồi bơi lên phía trên của bản vẽ. Oliver đang muốn rửa tay. Cậu ngồi xuống nắp lỗ thoát nước, với tay ra phía nào cũng được 80 xentimét, và đợi bánh xà phòng lại gần.

| Phút $x$ | Sang phải, $\cos x$ | Lên trên, $\sin x$ | $\cos^2x$ | $\sin^2x$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 0 |
| 1 | 0,5403 | 0,8415 | 0,2919 | 0,7081 |
| 2 | −0,4161 | 0,9093 | 0,1732 | 0,8268 |
| 3 | −0,9900 | 0,1411 | 0,9801 | 0,0199 |
| 4 | −0,6536 | −0,7568 | 0,4272 | 0,5728 |
| 5 | 0,2837 | −0,9589 | 0,0805 | 0,9195 |
| 6 | 0,9602 | −0,2794 | 0,9219 | 0,0781 |

Sáu phút sau, cậu đã xoay gần đủ một vòng mà vẫn chưa có xà phòng. Alice cộng hai cột cuối theo từng dòng. Dòng nào cũng ra 1.

![Hình 3. Bánh xà phòng ở các phút từ 0 đến 6, nhìn từ trên xuống. Oliver ngồi giữa, vòng xám là tầm tay của cậu.](figs/03-vi.svg)

Theo Pythagoras, $\cos^2x+\sin^2x$ là bình phương khoảng cách đến lỗ thoát nước. Vậy ở cả bảy thời điểm ấy, bánh xà phòng đều cách một mét. Còn những lúc ở giữa thì bảng không cho biết, nhưng luật thì cho biết. Theo quy tắc tích, đạo hàm của $\cos^2x$ là $2\cos x\cdot(-\sin x)$, đạo hàm của $\sin^2x$ là $2\sin x\cdot\cos x$. Bình phương này được bao nhiêu thì bình phương kia mất bấy nhiêu:

$$
(\cos^2x+\sin^2x)'=-2\cos x\sin x+2\sin x\cos x=0 .
$$

Đại lượng nào có đạo hàm luôn bằng 0 thì không thay đổi, điều này đã chứng minh ở Chương 8. Lúc đầu tổng ấy là 1. Vậy mãi mãi là 1:

$$
\cos^2x+\sin^2x=1 .
$$

Oliver có ngồi đó cả năm thì cũng thế. (Bác thợ ném cho cậu một bánh khác.)

::: {.verse}
**Ngồi đợi xà phòng**

| Cậu ngồi giữa hồ đợi
| Xà phòng bơi tới nơi.
| Phút sáu, sang bên phải,
| Phút tám, lên trên rồi.
|
| Chẳng nhanh mà chẳng nghỉ,
| Cách tay đúng một gang.
| Ai rảnh thì cứ đợi,
| Bánh xà phòng không sang.
:::

## Phút thứ mười

Hai bình phương cộng lại bằng 1, mà không bình phương nào âm. Vậy không bình phương nào lớn hơn 1, và mỗi mức nước luôn nằm giữa −1 và 1. Bây giờ hãy xem các ống đem gì đến bể 4 ở phút thứ 10:

| Ống số | Đem về, tính bằng mét | Tổng đến lúc này |
|---:|---:|---:|
| 1 | 10 | 10 |
| 3 | −166,67 | −156,67 |
| 5 | 833,33 | 676,67 |
| 7 | −1984,13 | −1307,46 |
| 9 | 2755,73 | 1448,27 |
| 11 | −2505,21 | −1056,94 |
| 13 | 1605,90 | 548,97 |
| ... | ... | ... |
| 19 | −82,21 | −16,81 |
| ... | ... | ... |
| 29 | 0,01 | −0,54 |

(Dấu chấm thay cho những ống không ghi ở đây, nhưng cột tổng vẫn tính cả chúng.) Riêng ống số 9 đem về hơn hai cây số rưỡi, riêng ống số 11 lấy đi hai cây số rưỡi. Ai mới thấy bảng này lần đầu cũng tưởng sắp có lụt. Nhưng sau ống số 9 các số hạng nhỏ dần, những cú nhảy lắng xuống, và đến ống số 29 thì mức nước là −0,54. Cuối cùng là −0,544.

Chỉ nhìn bảng số thì không đoán được rằng các số lớn như thế lại triệt tiêu nhau khéo đến vậy. Ta biết được là nhờ bánh xà phòng, vì ở phút thứ 10 nó cũng phải nằm đâu đó trên cái vòng ấy. *Khi dấu thay đổi, số hạng lớn chưa nói lên điều gì về tổng.*

![Hình 4. Bể 4 ở phút thứ 10, cộng dần từng ống. Những cú nhảy cuối cùng dừng ở −0,544.](figs/04-vi.svg)

![Hình 5. Hai mức nước từ phút 0 đến phút 10. Không mức nào ra khỏi dải từ −1 đến 1.](figs/05-vi.svg)

## Hai chặng nối nhau

Alice đã biết hai mức nước ở phút 1. Có thể từ đó suy ra phút 2 mà không cần đến ống nào không? Thoạt đầu cô thử nhân đôi. Bể 4 thành 1,683, mà không mức nào cao hơn 1 được.

Bây giờ hãy nghĩ đến hai chỗ xuất phát. Nếu bánh xà phòng xuất phát bên phải, tại $(1;0)$, thì sau $x$ phút sẽ ở $(\cos x;\sin x)$. Nếu xuất phát ở trên cùng, tại $(0;1)$, thì sẽ ở $(-\sin x;\cos x)$. Hãy kiểm tra theo luật: đạo hàm của $-\sin x$ là $-\cos x$, tức là số đối của mức thứ hai, còn đạo hàm của $\cos x$ là $-\sin x$, tức là mức thứ nhất. Và tại $x=0$ thì đúng là $(0;1)$.

Ở phút $y$, bánh xà phòng ở $(\cos y;\sin y)$. Đó là $\cos y$ lần chỗ xuất phát thứ nhất cộng $\sin y$ lần chỗ thứ hai. Cứ để xà phòng bơi thêm $x$ phút. Ở đây luật giúp ta. Nếu cả hai mức cùng tăng gấp đôi thì hai tốc độ cũng tăng gấp đôi, luật vẫn đúng. Nếu cộng hai đường bơi thì tốc độ cũng cộng lại: bể 3 có 0,3 mét và 0,2 mét thì bể 4 dâng 0,3 và 0,2, gộp lại là 0,5. Vậy ta được phép lấy $\cos y$ lần đường bơi thứ nhất cộng $\sin y$ lần đường bơi thứ hai, và lúc này bánh xà phòng ở

$$
\cos y\cdot(\cos x;\ \sin x)+\sin y\cdot(-\sin x;\ \cos x).
$$

Số thứ nhất trong hai ngoặc cho biết xà phòng sang phải bao nhiêu, số thứ hai cho biết lên trên bao nhiêu:

$$
\begin{aligned}
\cos(x+y)&=\cos x\cos y-\sin x\sin y,\\
\sin(x+y)&=\sin x\cos y+\cos x\sin y .
\end{aligned}
$$

![Hình 6. Vị trí ở phút y là pha trộn của hai chỗ xuất phát. Thêm x phút nữa thì vẫn cách pha ấy, nhưng từ hai đường bơi.](figs/06-vi.svg)

Lập luận này còn một kẽ hở. Có hai cặp mức nước cùng theo một luật, cùng xuất phát một chỗ. Hai cặp ấy có chắc phải đi cùng nhau không? Chắc, và chính bánh xà phòng đã cho ta thấy lý do. Hiệu của các mức cũng theo đúng luật ấy, nên tổng bình phương của hai hiệu không bao giờ thay đổi, mà lúc đầu tổng ấy là 0. Vậy lúc nào cũng là 0. *Hai đường bơi theo cùng một luật, xuất phát cùng một chỗ, thì là một.*

Với phút 2, ta đặt $x=1$ và $y=1$. Ta được $2\cdot0{,}8415\cdot0{,}5403=0{,}9093$ cho bể 4 và $0{,}2919-0{,}7081=-0{,}4162$ cho bể 3. Trong bảng là −0,4161, vì ta tính bằng các số đã làm tròn. Từ phút 2, cũng bằng cách ấy với $x=y=2$, ta được phút 4, rồi phút 8. Từ thời cổ đại, các nhà thiên văn đã lập những bảng số dài nhờ các công thức kiểu này: tính vất vả vài giá trị đầu, rồi cộng dần mà suy ra các giá trị còn lại.

## Con đường đã đi

![Hình 7. Từ luật cãi nhau có ba con đường đi ra.](figs/07-vi.svg)

Ở phút thứ 6, bánh xà phòng gần về lại chỗ cũ, nhưng chưa đúng hẳn. Bao giờ thì xà phòng lại đi qua đúng chỗ ấy? Alice nhìn mức nước bể 3. Ở phút 1 là 0,54, ở phút 2 là −0,42. Vậy có một lúc nào đó ở giữa, bể 3 ngang đúng vạch, và trên bản vẽ thì bánh xà phòng nằm thẳng phía trên lỗ thoát nước. Cô hỏi bác thợ đó là lúc nào. Bác chỉ bảo đó là một con số có người bà con rất nổi tiếng. Con số nào vậy?

## Bí mật toán học

> **Định nghĩa.** Với mỗi số thực $x$:
>
> $$
> \cos x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k}}{(2k)!},\qquad \sin x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k+1}}{(2k+1)!} .
> $$
>
> **Quy tắc.** Với mọi số thực $x$ và $y$: $\sin'=\cos$ và $\cos'=-\sin$; $\cos^2x+\sin^2x=1$; và
>
> $$
> \begin{aligned}
> \cos(x+y)&=\cos x\cos y-\sin x\sin y,\\
> \sin(x+y)&=\sin x\cos y+\cos x\sin y .
> \end{aligned}
> $$

Cách đọc các ký hiệu: $\cos^2x$ viết gọn cho $(\cos x)^2$. Thừa số $(-1)^k$ bằng 1 khi $k$ chẵn, bằng $-1$ khi $k$ lẻ, còn $2k$ và $2k+1$ lần lượt chạy qua các số chẵn và các số lẻ.

Để chứng minh hai công thức cộng ở cuối, ta giữ $y$ cố định, gọi $g(x)$ và $f(x)$ là vế trái trừ vế phải ở dòng thứ nhất và ở dòng thứ hai. Khi đó $f'=g$ và $g'=-f$, nên $(f^2+g^2)'=2fg-2gf=0$. Tại $x=0$ cả hai đều bằng 0. Vậy $f^2+g^2=0$ với mọi $x$, và $f=g=0$.

Với $0\le x\le2$, từ số hạng thứ hai trở đi các số hạng nhỏ dần, còn dấu thì đổi luân phiên. Vì thế giá trị nằm giữa hai tổng riêng liên tiếp bất kì (Chương 4):

$$
1-\frac{x^2}{2}\le\cos x\le1-\frac{x^2}{2}+\frac{x^4}{24},\qquad x-\frac{x^3}{6}\le\sin x\le x .
$$

Cosin chỉ có lũy thừa chẵn, nên $\cos(-x)=\cos x$. Sin chỉ có lũy thừa lẻ, nên $\sin(-x)=-\sin x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\sin'=\cos$, $\cos'=-\sin$ | Hai bể cãi nhau đúng luật | Mọi điều khác đều từ đây mà ra |
| Hai chuỗi | Các ống của vòi thứ nhất, chia lần lượt | Tính giá trị |
| $\cos^2x+\sin^2x=1$ | Oliver ngồi trên lỗ thoát nước | Cả hai nằm giữa −1 và 1 |
| Đạo hàm luôn bằng 0 | Bên này được thì bên kia mất | Chứng tỏ một đại lượng không đổi |
| Số hạng lớn, tổng nhỏ | Hai cây số rưỡi lên rồi xuống | Khỏi sợ phút thứ 10 |
| Công thức cộng | Pha trộn hai chỗ xuất phát | Từ giá trị cũ ra giá trị mới |

## Thử nghĩ xem

1. Dùng ba ống của bể 4 để tính $\sin\frac12$. Sai số lớn nhất có thể là bao nhiêu?
2. Bác thợ cho hai bể bắt đầu cãi nhau khi bể 3 cao hơn vạch 3 mét, bể 4 cao hơn vạch 4 mét. Bánh xà phòng bơi cách lỗ thoát nước bao xa?
3. Oliver mắc nhầm sợi xích, thế là mức bể 4 bằng bao nhiêu thì bể 3 lại *dâng lên* bấy nhiêu. Nếu lúc đầu là 1 và 0 thì ra những chuỗi nào? Bánh xà phòng có còn giữ khoảng cách không?

::: {.answers}
**Lời giải.** 1. $\frac12-\frac1{48}+\frac1{3840}=0{,}479427$. Ống tiếp theo sẽ lấy bớt $\frac{1}{128\cdot5040}$, chưa đến hai phần triệu, và sai số không lớn hơn số ấy. 2. Bình phương khoảng cách là $9+16=25$, mà theo luật thì không đổi. Vậy bánh xà phòng luôn cách lỗ thoát nước 5 mét. Cái hồ phải đủ rộng mới được. 3. Khi đó không còn gì bị lấy bớt nữa. Mọi dấu đều là cộng: bể 3 được $1+\frac{x^2}2+\frac{x^4}{24}+\cdots$, bể 4 được $x+\frac{x^3}6+\cdots$. Gộp lại chính là vòi thứ nhất. Mức nước tăng mãi không dừng, còn bánh xà phòng thì ra khỏi hồ. (Ba truyện nữa ta sẽ gặp lại hai chuỗi này.)
:::

## Ghi chú lịch sử

**Nếp gấp do nhầm.** Từ "sin" ra đời từ một chuỗi hiểu lầm. Ở Ấn Độ, khoảng năm 500, Aryabhata lập bảng các nửa dây cung và gọi chúng là *jya*. Người Ả Rập mượn từ này theo âm thành *jiba*, một chữ không có nghĩa. Người viết đời sau đổi thành *jaib*, còn từ này thì có thật, nghĩa là nếp gấp. Vì vậy những người dịch sang tiếng Latinh viết là *sinus*, cũng nghĩa là nếp gấp. Hai chuỗi vô hạn ở trên cũng đến từ Ấn Độ. Madhava tìm ra chúng vào khoảng năm 1400, hơn hai trăm năm trước khi châu Âu tìm lại được.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Trigonometric functions" và "Madhava", MacTutor History of Mathematics, Đại học St Andrews.*
