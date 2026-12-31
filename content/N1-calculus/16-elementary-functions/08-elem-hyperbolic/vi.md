---
title: Sợi xích giữa hai cái móc
form: 2
quote: "Tôi từng được treo trong những phòng tắm sang hơn thế này nhiều."
by: "Sợi xích"
---

Chín giờ, sợi xích nằm trên xe cút kít đến nhà tắm. Chín rưỡi, xích đã treo trên hai cái móc, và chẳng chịu đi theo đường vẽ trên tường.

Oliver đổ lỗi cho sợi xích. Đường vẽ là một parabol đâu ra đấy: điểm thấp nhất cách sàn 1 mét, hai đầu dừng đúng ở hai cái móc, một cái cách điểm giữa 2 mét về bên trái, một cái 2 mét về bên phải. Sợi xích cũng treo ở hai cái móc ấy, cũng có điểm thấp nhất ấy. Vậy mà ở quãng giữa, xích võng xuống thấp hơn nét sơn. Alice trèo lên ghế đo cả hai.

| Cách điểm giữa (mét) | Nét sơn | Sợi xích |
|---:|---:|---:|
| 0 | 1,00 | 1,00 |
| 0,5 | 1,17 | 1,13 |
| 1 | 1,69 | 1,54 |
| 1,5 | 2,55 | 2,35 |
| 2 | 3,76 | 3,76 |

![Hình 1. Parabol được vẽ trước (nét đứt) và sợi xích đến sau. Cả hai chung hai cái móc và chung điểm thấp nhất.](figs/01-vi.svg)

Chỗ thì lệch 15 xentimét, chỗ thì lệch 20. Không mắt xích nào bị kẹt, hai bạn đã rung thử hai lần, lần nào xích cũng trở về đúng những độ cao ấy. Vậy là xích có theo một quy luật, chỉ có điều quy luật ấy không phải là bình phương.

## Vòi thứ nhất, chạy xuôi và chạy ngược

Con số 1,54 trông quen quen. Hồi bể 3 và bể 4 cãi nhau, có lần Oliver mắc nhầm sợi xích, thế là chẳng ai bị lấy bớt chút nước nào. Khi ấy ở phút 1, mực nước bể 3 sẽ là

$$
1+\frac12+\frac1{24}+\frac1{720}+\cdots=1{,}5431 .
$$

Đây là các ống số chẵn của vòi thứ nhất, và ống nào cũng chảy vào. Làm sao chỉ lấy các ống số chẵn mà khỏi phải khóa từng ống số lẻ bằng tay? Bác thợ lấy vòi thứ nhất ở phút $x$, rồi lấy cả ở phút $-x$, tức là $x$ phút trước lúc bắt đầu. Trong $e^{-x}$, ống số lẻ nào cũng mang dấu trừ. Cộng hai số lại thì các ống số lẻ triệt tiêu, còn các ống số chẵn có mặt hai lần. Vậy ta lấy một nửa:

$$
\cosh x=\frac{e^x+e^{-x}}2=1+\frac{x^2}{2}+\frac{x^4}{24}+\cdots
$$

Đó là **cosin hyperbolic**. Còn nếu lấy hiệu thì các ống số lẻ ở lại, và ta được **sin hyperbolic**:

$$
\sinh x=\frac{e^x-e^{-x}}2=x+\frac{x^3}{6}+\frac{x^5}{120}+\cdots
$$

| $x$ | $e^x$ | $e^{-x}$ | $\cosh x$ | $\sinh x$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 |
| 0,5 | 1,6487 | 0,6065 | 1,1276 | 0,5211 |
| 1 | 2,7183 | 0,3679 | 1,5431 | 1,1752 |
| 1,5 | 4,4817 | 0,2231 | 2,3524 | 2,1293 |
| 2 | 7,3891 | 0,1353 | 3,7622 | 3,6269 |

Cột thứ tư chính là sợi xích, ở mọi chỗ mà Alice đã đo. Cột này cũng cho biết vì sao xích nhìn từ bên trái hay bên phải đều như nhau, trong khi vòi thứ nhất thì không: đổi $x$ với $-x$ chỉ là đổi chỗ hai số hạng của tổng.

![Hình 2. Vòi thứ nhất chạy xuôi, vòi thứ nhất chạy ngược, và ở chính giữa hai đường là cosin hyperbolic.](figs/02-vi.svg)

Nhưng năm phép đo khớp nhau thì chưa phải là chứng minh. Sợi xích nào treo tự do cũng có hình như thế, chỉ phóng to hay thu nhỏ mà thôi; ở đây ta tạm tin. Dù vậy vẫn có thể nhìn ra lý do nằm ở đâu, và muốn thế thì phải tính đạo hàm.

## Mỗi mắt xích gánh gì

Đạo hàm của $e^{-x}$ là $-e^{-x}$, theo quy tắc đạo hàm của hàm hợp ở Chương 7. Vì vậy đạo hàm của tổng là hiệu, còn đạo hàm của hiệu là tổng:

$$
\cosh'=\sinh,\qquad \sinh'=\cosh .
$$

Chẳng có dấu trừ nào. Ở cosin và sin thì có một dấu trừ, và chính dấu trừ ấy cứ kéo nước quay lại mãi.

Bây giờ hãy nhìn một mắt xích. Ở điểm thấp nhất, xích nằm ngang và bên dưới chẳng treo gì. Lên cao hơn, mỗi mắt phải gánh cả đoạn xích từ chỗ mình xuống đến điểm thấp nhất, và gánh càng nặng thì dựng càng dốc. Với sợi xích của ta thì quy luật rất gọn: mắt nào gánh 1 mét xích thì ở đó độ dốc là 1, mắt nào gánh 2 mét thì độ dốc là 2. (Điều này ta cũng tạm tin: lực là chuyện của vật lý, còn độ dài của đường cong thì để đến N2. Với sợi xích lớn hơn thì các con số sẽ khác.) Độ dốc tại $x$ là đạo hàm của $\cosh$, tức là $\sinh x$. Vậy cách điểm giữa một mét thì độ dốc là 1,1752, và mắt xích ở đó đang gánh 1,1752 mét xích.

![Hình 3. Cách điểm giữa một mét, độ dốc của xích bằng độ dài đoạn xích từ điểm thấp nhất đến đó.](figs/03-vi.svg)

"Thế thì cho xích gánh thứ khác," Oliver nói. Cậu ôm khăn ướt từ phòng giặt ra vắt lên xích, cứ thẳng trên mỗi viên gạch lát sàn thì một chiếc, cả thảy mười một chiếc. Sợi xích trĩu xuống một chút ở giữa, nhích lên một chút ở hai bên. Thêm mỗi chiếc khăn, xích lại giống parabol hơn, tuy có võng sâu hơn parabol của cậu một chút. Hóa ra cậu đúng một nửa. Nếu sức nặng rải đều theo chiều ngang của sàn, còn bản thân sợi xích thì nhẹ không đáng kể, thì mắt ở xa điểm giữa gấp đôi sẽ gánh nặng gấp đôi. Vậy độ dốc tăng theo $x$, mà đường cong có độ dốc như thế là một parabol. Dây cáp của cầu treo gánh mặt đường nặng theo đúng kiểu ấy. Gỡ khăn ra, xích lại trở về với $\cosh$.

::: {.verse}
**Lời sợi xích**

| Người ta vẽ sẵn con đường,
| Treo tôi lên móc, bảo: "Nương theo này!"
| Tôi buông từng mắt xuống đây,
| Mắt cao gánh trọn đoạn dây móc vào.
|
| Đáy thì chẳng gánh mắt nào,
| Nằm ngang, chẳng biết trên cao nhọc nhằn.
| Đường nào đúng? Chớ băn khoăn,
| Cứ nhìn mỗi mắt phải oằn bao nhiêu.
:::

## Chỉ một dấu trừ

Oliver viết bốn cái tên lên một chiếc khăn thành hai hàng, cos và sin, cosh và sinh, rồi bảo người ta chỉ thêm có một chữ h chứ có gì đâu. Ở gần 0 thì cậu đúng: cặp mới và cặp cũ gần như không phân biệt được. Đi xa về bên phải thì khác. Ở đó $e^{-x}$ gần như chẳng còn gì, nên cả hai hàm số mới đều tiến sát tới một nửa của vòi thứ nhất. (Về bên trái thì $\cosh$ cũng lên cao như vậy, còn $\sinh$ xuống sâu mãi.) Tại $x=10$, mỗi hàm số khoảng 11013.

![Hình 4. Tại 0, hai nửa khởi đầu giống cosin và sin. Xa về bên phải, cả hai tiến sát tới một nửa của vòi thứ nhất (nét đứt).](figs/04-vi.svg)

Với cosin và sin ta còn có $\cos^2x+\sin^2x=1$. Cặp mới thì sao? Cộng hai hàm số lại, các ống số chẵn và các ống số lẻ ghép thành vòi thứ nhất như cũ. Lấy hiệu thì được vòi thứ nhất chạy ngược:

$$
\cosh x+\sinh x=e^x,\qquad \cosh x-\sinh x=e^{-x}.
$$

Nhân hai đẳng thức với nhau. Bên phải là $e^0=1$, bên trái là hiệu hai bình phương:

$$
\cosh^2x-\sinh^2x=1 .
$$

Tại $x=1$ thì đó là $2{,}381-1{,}381$. Chỉ một dấu trừ mà bức tranh đổi hẳn. Điểm $(\cos x;\sin x)$ chạy quanh đường tròn và về nhà sau $2\pi$. Điểm $(\cosh x;\sinh x)$ chạy trên một đường gọi là **hypebol**, và không bao giờ trở lại. Tên của hai hàm số bắt nguồn từ đó.

![Hình 5. Bên trái là bánh xà phòng trên đường tròn, bên phải là điểm có tọa độ cosh x và sinh x trên hypebol. Cả hai vẽ tại x = 1.](figs/05-vi.svg)

| | $\cos$ và $\sin$ | $\cosh$ và $\sinh$ |
|---|---|---|
| Ghép từ | ống chẵn và ống lẻ, dấu luân phiên | ống chẵn và ống lẻ, toàn dấu cộng |
| Đạo hàm | $\cos'=-\sin$, $\sin'=\cos$ | $\cosh'=\sinh$, $\sinh'=\cosh$ |
| Bình phương | $\cos^2+\sin^2=1$ | $\cosh^2-\sinh^2=1$ |
| Độ lớn | luôn từ $-1$ đến $1$ | $\cosh x\ge1$, $\sinh$ nhận mọi giá trị |
| Nhịp | lặp lại sau $2\pi$ | $\sinh$ không nhận giá trị nào hai lần |

## Ngọn đèn ở độ cao hai mét

Bác thợ muốn treo một ngọn đèn lên xích, cách sàn đúng 2 mét. Treo ở chỗ nào? Ta tìm $x$ sao cho $\cosh x=2$, tức là $e^x+e^{-x}=4$. Hai số chưa biết thì phiền, nhưng thật ra chỉ có một: đặt $u=e^x$ thì số kia là $\frac1u$. Nhân với $u$:

$$
u+\frac1u=4,\qquad u^2-4u+1=0,\qquad u=2\pm\sqrt3 .
$$

Từ $u$ quay về $x$ thì đã có logarit:

$$
x=\ln(2+\sqrt3)=1{,}317,\qquad x=\ln(2-\sqrt3)=-1{,}317 .
$$

Có hai chỗ, mỗi bên một chỗ, vì hai bên sợi xích như nhau. Ngọn đèn được treo ở bên phải. Vậy muốn đi ngược từ $\cosh$ về $x$ thì không cần hàm số nào mới, logarit là đủ. Còn vì sao hai họ hàm số giống nhau đến thế, tuy một họ cứ chạy vòng tròn, thì đó là câu chuyện của số phức.

![Hình 6. Xích cao 2 mét ở hai chỗ. Ngọn đèn treo ở một trong hai chỗ ấy.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Hai nửa của vòi thứ nhất dẫn đến ba điều không cần đến nhau: độ dốc cùng sợi xích, đường hypebol, và đường về bằng logarit.](figs/07-vi.svg)

Bác thợ sơn đè lên đường parabol. Buổi tối, bác đẩy từ trong kho ra một cái tủ cao. Tủ đựng các khớp nối bằng đồng, mỗi ngăn kéo mang một số: ngăn số 7 chứa mọi khớp nối có độ dài là một số nguyên lần một phần bảy. Đi dọc theo tủ bao xa thì phía trước vẫn còn ngăn kéo. Bác có đơn đặt hai khớp nối, một cái dài $e$, một cái dài $\pi$. Phải tìm trong những ngăn nào?

## Bí mật toán học

> **Định nghĩa.** Với mỗi số thực $x$:
>
> $$
> \begin{aligned}
> \cosh x&=\frac{e^x+e^{-x}}2=\sum_{k=0}^\infty\frac{x^{2k}}{(2k)!},\\
> \sinh x&=\frac{e^x-e^{-x}}2=\sum_{k=0}^\infty\frac{x^{2k+1}}{(2k+1)!}.
> \end{aligned}
> $$
>
> **Các quy tắc.** $\cosh'=\sinh$, $\sinh'=\cosh$ và $\cosh^2x-\sinh^2x=1$. Ngoài ra $\cosh x\ge1$, và $\sinh$ nhận mỗi giá trị thực đúng một lần.
>
> **Đường về.** Nếu $\sinh x=y$ thì $x=\ln\left(y+\sqrt{y^2+1}\right)$.

Cách đọc các ký hiệu: cosh đọc là "cosin hyperbolic", sinh đọc là "sin hyperbolic", chữ h là viết tắt của hyperbolic. $\cosh^2x$ nghĩa là $(\cosh x)^2$.

Vì sao $\sinh$ nhận mỗi giá trị đúng một lần? Mọi số hạng trong tổng của $\cosh$ đều không âm và số hạng đầu là 1, nên $\cosh x\ge1$. Đó là đạo hàm của $\sinh$, vậy $\sinh$ đi lên ở mọi chỗ. Với $x\ge0$, tổng cho ta $\sinh x\ge x$, còn với $-x$ thì cũng thế nhưng mang dấu trừ. Vậy $\sinh$ vượt mọi độ cao ở cả hai phía, và theo Chương 6 thì không bỏ sót độ cao nào. Với $\cosh$ thì khác: giá trị 2 được nhận hai lần, còn 0 thì không lần nào.

Đường về của $\sinh$ đi giống như với ngọn đèn: $u-\frac1u=2y$ cho $u^2-2yu-1=0$, nên $u=y\pm\sqrt{y^2+1}$. Nghiệm mang dấu trừ là số âm, không thể là $e^x$. Vậy ở đây chỉ còn một chỗ.

Cũng có công thức cộng, chứng minh bằng cách nhân các lũy thừa của $e$ ra:

$$
\begin{aligned}
\cosh(x+y)&=\cosh x\cosh y+\sinh x\sinh y,\\
\sinh(x+y)&=\sinh x\cosh y+\cosh x\sinh y.
\end{aligned}
$$

Sợi xích võng ít hơn hay nhiều hơn thì có hình $a\cosh\frac xa$ với một số $a>0$. Sợi xích của chúng ta có $a=1$ mét.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\cosh x=\frac{e^x+e^{-x}}2$ | Vòi thứ nhất chạy xuôi và chạy ngược | Lấy riêng các ống số chẵn |
| $\sinh x=\frac{e^x-e^{-x}}2$ | Còn các ống số lẻ ở lại | Độ dốc của sợi xích |
| Cứ treo lên là parabol? | Nét sơn ở trên, xích ở dưới | Hỏi xem đường cong gánh gì |
| $\cosh^2x-\sinh^2x=1$ | Đường cong không trở lại | Một điểm trên hypebol |
| $u=e^x$ | Hai số chưa biết còn một | Đường về bằng $\ln$ |

## Thử nghĩ xem

1. Tính đúng $\cosh(\ln2)$ và $\sinh(\ln2)$, rồi kiểm tra quy tắc về bình phương.
2. Hàm $\sinh$ có giá trị 1 tại đâu?
3. Xích thấp hơn parabol ở những chỗ nào? Hãy so sánh hai đường ở giữa hai cái móc, rồi nghĩ xem nếu cả hai kéo dài ra ngoài móc thì sao. (Lấy "độ cao trừ 1" chia cho $x^2$.)

::: {.answers}
**Lời giải.** 1. $e^{\ln2}=2$ và $e^{-\ln2}=\frac12$, nên $\cosh(\ln2)=\frac54$ và $\sinh(\ln2)=\frac34$. Các bình phương: $\frac{25}{16}-\frac9{16}=1$. 2. Tại $\ln(1+\sqrt2)=0{,}8814$, ngoài ra không còn chỗ nào. 3. Với parabol, thương luôn là 0,6905. Với xích, thương là $\frac12+\frac{x^2}{24}+\frac{x^4}{720}+\cdots$, và tăng theo $x>0$. Tại hai cái móc thì hai thương bằng nhau. Vậy ở giữa hai móc, trừ điểm chính giữa, xích thấp hơn, còn ra ngoài móc thì xích sẽ cao hơn.
:::

## Ghi chú lịch sử

**Đường cong của sợi xích.** Galileo cho rằng sợi xích treo có hình parabol. Joachim Jungius chỉ ra điều đó sai, và kết quả của ông được công bố năm 1669. Vậy thì đường cong ấy là gì? Suốt một thời gian dài không ai trả lời được. Jacob Bernoulli đem câu hỏi ra thách mọi người, và năm 1691 có ba lời giải gửi đến: của Leibniz, của Huygens và của chính em trai Jacob là Johann. Tên của đường cong thì Huygens đã đặt từ năm 1690, trong một lá thư gửi Leibniz. Ông gọi là catenary, từ chữ Latinh nghĩa là sợi xích.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Catenary" và "Joachim Jungius", MacTutor History of Mathematics, Đại học St Andrews.*

**Người của những dòng sông.** Vincenzo Riccati, một tu sĩ dòng Tên, nghiên cứu các hàm số hyperbolic trong những cuốn sách in từ năm 1757 đến năm 1767. Ông tìm ra công thức cộng, đạo hàm và mối liên hệ của các hàm số này với hàm mũ. Người ta hay nêu Johann Heinrich Lambert là người đầu tiên, nhưng đến năm 1770 Lambert mới viết về chúng. Riccati cũng rất am hiểu về nước. Theo lệnh của chính quyền, ông làm các công trình chống lũ trên những con sông Reno, Po, Adige và Brenta. Công việc của ông đã giữ cho vùng đất quanh Venice và Bologna khỏi ngập.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Vincenzo Riccati", MacTutor History of Mathematics, Đại học St Andrews.*
