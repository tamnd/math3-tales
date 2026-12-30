---
title: Bốn hình vuông lúc nào cũng đủ
form: 2
quote: "Tôi chơi đàn là vì cái bánh. Cứ cho cái bánh một sàn riêng, tôi sẽ chơi đúng nốt."
by: "Người kéo vĩ cầm thứ hai trong ban nhạc"
---

Bác Rennagrun cắn một miếng bánh và cắn trúng một lá thư.

Thư của làng bảy người, bánh cũng của làng ấy. Họ viết trên giấy đẹp rồi nướng vào giữa ruột bánh cho khỏi thất lạc. *Kính gửi bác thợ lát sàn,* thư viết, *theo lệ, người nhảy có một sàn và ban nhạc có một sàn, vì cả hai đều cần. Chúng tôi đã bàn kỹ. Ở làng chúng tôi, cái bánh cũng cần một sàn để đặt bàn. Bà cũng cần một sàn, vì Bà muốn ngồi ghế xem mọi người nhảy. Làng chúng tôi vẫn bảy người.*

Bác Rennagrun đọc to lên, rồi xin lỗi tờ giấy, vì bác đã lỡ cắn mất một góc. Bác lấy bảy viên gạch trên xe xuống. Bốn viên làm sàn cho người nhảy. Một viên cho ban nhạc, một viên cho cái bánh, một viên cho Bà. Bác đứng dậy đếm xem trên xe còn mấy viên. Không còn viên nào.

"Thế những làng đến sau thì sao ạ?" cô bé Alice hỏi, mắt vẫn để ý phần bánh còn lại. "Bốn sàn có đủ cho *tất cả mọi người* không?"

## Sàn lớn nhất trước đã

![Hình 1. Xe bảy viên lát thành bốn sàn: 4 + 1 + 1 + 1.](figs/01-vi.svg)

Luật mới là thế này. Xe $n$ viên được lát thành bốn sàn vuông, $n=a^2+b^2+c^2+d^2$. Sàn có thể để trống, nên xe nào lát được hai sàn thì cũng lát được bốn. Làng mười một người có thể quay lại, vì $11=9+1+1+0$, và bây giờ bác làm bánh đã có chỗ.

Cậu bé Oliver bắt tay vào ngay, và cậu có cách riêng. Lát sàn lớn nhất có thể, rồi lát sàn lớn nhất từ chỗ còn lại, cứ thế mà làm. Trong một hồi lâu mọi việc đều ổn. Rồi đến xe hai mươi ba viên.

![Hình 2. Xe hai mươi ba viên. Ai bắt đầu bằng sàn lớn nhất thì cần năm sàn. Bắt đầu bằng chín viên thì bốn sàn là đủ.](figs/02-vi.svg)

Cậu lát mười sáu viên, rồi bốn viên, thế là còn ba viên lẻ mà chỉ còn hai sàn. Nhưng $23=9+9+4+1$. Vậy cách làm tham lam có thể hỏng ở chỗ cách khác vẫn được, và khi hỏng thì chẳng ai biết là tại xe gạch hay tại cách làm.

| Xe gạch | Bốn sàn |
|---:|---|
| $7$ | $4+1+1+1$ |
| $15$ | $9+4+1+1$ |
| $23$ | $9+9+4+1$ |
| $28$ | $25+1+1+1$ |
| $1001$ | $961+36+4+0$ |

Alice thử thêm hai mươi xe nữa, xe nào cũng được. Cô nghĩ biết đâu chỉ là các xe nhỏ gặp may, còn ở tận đâu đó, chừng một trăm nghìn viên, sẽ có một xe cần đến sàn thứ năm. Có thử mãi thì cũng không biết được. Dù bạn đã thử đến một triệu, xe thứ một triệu lẻ một vẫn chưa hứa với bạn điều gì.

## Bốn cạnh nhân bốn cạnh

Với hai sàn, biết các phần của xe gạch là một điều có ích. Quy tắc nhân ở truyện 6.3 gộp hai xe tốt thành một xe tốt. Có quy tắc như thế cho bốn sàn không? Có, và ta chỉ còn biết ngạc nhiên rằng đã có người tìm ra. Leonhard Euler viết ra nó năm 1748:

$$\begin{gathered}(a^2+b^2+c^2+d^2)(w^2+x^2+y^2+z^2)=\\(aw+bx+cy+dz)^2+(ax-bw+cz-dy)^2\\{}+(ay-bz-cw+dx)^2+(az+by-cx-dw)^2\end{gathered}$$

Trông như một tai nạn trong nhà in. Nhưng ta có thể kiểm tra bằng tay, và chỉ phải xem hai loại số hạng.

![Hình 3. Bốn cạnh mới. Mỗi hàng có bốn tích, và mỗi tích trong mười sáu tích xuất hiện đúng một lần.](figs/03-vi.svg)

Khi bình phương bốn hàng rồi cộng lại, trước hết ta được bình phương của từng tích trong mười sáu tích, như $a^2w^2$. Gộp lại, chúng đúng là vế trái. Sau đó đến các số hạng pha trộn. Chẳng hạn hàng thứ nhất có $2\cdot aw\cdot bx$. Hàng thứ hai có $2\cdot ax\cdot(-bw)$. Vẫn bốn chữ ấy nhưng trái dấu, nên chúng triệt tiêu nhau. Các số hạng khác cũng vậy.

Thế là tích của hai xe lát được bốn sàn cũng là một xe lát được bốn sàn. Các xe $0$ và $1$ vốn là số chính phương, mọi số khác đều là tích của các số nguyên tố, và $2=1+1+0+0$. *Lát được các số nguyên tố lẻ thì lát được tất cả.*

Ba sàn có đủ không? Với ba sàn thì ngay cả một quy tắc như thế cũng không có. $3=1+1+1$ và $21=16+4+1$, nhưng với $3\cdot21=63$ thì ba bình phương không đủ, bạn thử hết các trường hợp là thấy. Sau số hai, bốn là số đầu tiên mà phép nhân này làm được.

## Tám vị khách và bảy chiếc ghế

Vậy cho $p$ là một số nguyên tố lẻ. Tìm ngay bốn bình phương cho $p$ thì khó. Tìm cho *một bội nào đó* của $p$ thì đỡ khó hơn nhiều. Ta làm bằng những chiếc ghế, như ở truyện 6.1.

Lấy $p=7$. Bốn vị khách đầu mang các số $x=0,1,2,3$, và mỗi người ngồi vào chiếc ghế mang số dư của $x^2$. Bốn vị khách nữa mang các số $y=0,1,2,3$, và họ ngồi vào ghế mang số dư của $-1-y^2$.

![Hình 4. Bảy chiếc ghế cho số nguyên tố 7. Khách màu xanh ngồi theo số dư của bình phương, khách màu cam theo số dư của −1 − y². Trên ghế 4 có hai người gặp nhau: x = 2 và y = 3.](figs/04-vi.svg)

Hai người cùng nhóm không bao giờ chung ghế. Nếu $7$ là ước của $x^2-x'^2=(x-x')(x+x')$ thì $7$ phải là ước của một trong hai ngoặc, mà cả hai đều nhỏ hơn $7$. Vậy có tám khách, mỗi nhóm bốn người, và có bảy chiếc ghế. Phải có một người nhóm đầu ngồi chung với một người nhóm sau. Ở đây chuyện ấy còn xảy ra hai lần. Hãy lấy ghế $4$, với $x=2$ và $y=3$:

$$2^2+3^2+1^2+0^2=14=2\cdot7$$

Với số nguyên tố lẻ $p$ nào cũng thế. Các số chạy từ $0$ đến $\tfrac{p-1}2$, tức là mỗi nhóm có $\tfrac{p+1}2$ khách và tất cả có $p+1$ khách. Hai người chung ghế cho $x^2+y^2+1^2+0^2=m\cdot p$. Và $m$ nhỏ hơn $p$, vì $x$ và $y$ đều nhỏ hơn $\tfrac p2$, nên tổng nhỏ hơn $\tfrac{p^2}2+1$, mà số này nhỏ hơn $p^2$.

## Bội chẵn thì chia đôi

Bây giờ ta có một bội, nhưng ta muốn chính $p$ cơ. Bác Rennagrun nhìn bốn sàn của xe mười bốn viên, $9+4+1+0$, và không biết làm sao để có bảy. Nửa của chín viên thì đâu thành sàn. Nhưng hai sàn gộp lại thì chia đôi được. Lấy hai cạnh $a$ và $b$ cùng lẻ hoặc cùng chẵn. Khi đó nửa tổng và nửa hiệu của chúng là số nguyên, và

$$\left(\tfrac{a+b}2\right)^2+\left(\tfrac{a-b}2\right)^2=\tfrac{a^2+b^2}2$$

Hai cạnh $3$ và $1$ thành $2$ và $1$. Hai cạnh $2$ và $0$ thành $1$ và $1$. Và $4+1+1+1=7$, đúng những sàn mà ngôi làng đã xin.

![Hình 5. Chia đôi hai cặp sàn. Chín và một thành bốn và một, bốn và không thành một và một.](figs/05-vi.svg)

Lúc nào cũng tìm được những cặp như thế sao? Nếu tổng là số chẵn thì số các cạnh lẻ là số chẵn: không, hai hoặc bốn. Vậy bao giờ cũng ghép được lẻ với lẻ và chẵn với chẵn.

## Bội lẻ cũng nhỏ đi

Nếu $m$ lẻ và khác $1$ thì không chia đôi được. Lấy $21=3\cdot7$ với các sàn $16+4+1+0$, vậy $m=3$ và các cạnh là $4,2,1,0$. Lần này hãy thay mỗi cạnh bằng số dư khi chia cho $3$, nhưng lấy số dư *gần không nhất*, và cho phép dấu trừ: $1,-1,1,0$. Đó là những số nhỏ. Tổng bình phương của chúng là $3=3\cdot1$, lại là một bội của $m$, vì điều đó do các số dư quyết định.

Giờ đến lượt Euler. Đặt $a,b,c,d=4,2,1,0$ và $w,x,y,z=1,-1,1,0$ vào quy tắc của ông. Bốn cạnh mới là $3$, $-6$, $3$ và $3$, và tổng bình phương của chúng là $21\cdot3=63$. Cạnh nào cũng chia hết cho $3$. Còn lại các cạnh $1,-2,1,1$, và

$$1^2+2^2+1^2+1^2=7$$

Đây không phải là may mắn. Viết bội ấy là $m\cdot p$, và tổng bình phương của các số dư nhỏ là $m\cdot r$.

- Cả bốn cạnh mới đều là bội của $m$. Cạnh thứ nhất có cùng số dư với $a^2+b^2+c^2+d^2$, tức là $0$. Cạnh thứ hai có cùng số dư với $ab-ba+cd-dc=0$, và hai cạnh còn lại cũng giống cạnh thứ hai.
- Vậy có thể chia mỗi cạnh cho $m$, và chia tổng cho $m^2$. Từ $mp\cdot mr$ còn lại $r\cdot p$.
- Và $r$ nhỏ hơn $m$, vì mỗi số dư ấy có độ lớn nhỏ hơn $\tfrac m2$, nên bốn bình phương cộng lại nhỏ hơn $m^2$.

Có thể xảy ra $r=0$ không? Khi đó mọi số dư đều bằng $0$, nên $m$ là ước của cả bốn cạnh, $m^2$ là ước của $mp$, và $m$ là ước của số nguyên tố $p$. Nhưng $m$ nằm giữa $1$ và $p$. Vậy chuyện đó không xảy ra.

Thế là mỗi bội dẫn đến một bội nhỏ hơn, cho đến khi $m=1$. Một con đường như vậy, trên đó các số nguyên dương nhỏ dần và buộc phải dừng, gọi là **phép xuống thang**. Đây là các bậc thang cho số $67$. Những chiếc ghế đã cho $26^2+23^2+1^2+0^2=1206$:

| Bội | $m$ | Bốn cạnh |
|---:|---:|---|
| $1206$ | $18$ | $26$, $23$, $1$, $0$ |
| $603$ | $9$ | $13$, $13$, $12$, $11$ |
| $335$ | $5$ | $18$, $3$, $1$, $1$ |
| $134$ | $2$ | $8$, $6$, $5$, $3$ |
| $67$ | $1$ | $7$, $4$, $1$, $1$ |

![Hình 6. Phép xuống thang cho 67. Số m chẵn thì chia đôi, số m lẻ thì thay bằng r nhỏ hơn, và khi đến 1 thì lát được số nguyên tố.](figs/06-vi.svg)

Vậy là chắc chắn. *Mỗi số là tổng của bốn bình phương*, và không xe gạch nào vượt đồi tới đây lại cần đến sàn thứ năm. Joseph-Louis Lagrange là người đầu tiên công bố một chứng minh, vào năm 1770.

## Chiếc hộp khóa

Ngoài bác Rennagrun thì ai cần đến chuyện này? Hãy tưởng tượng bạn khóa một con số trong hộp. Đó có thể là giá bạn trả trong một cuộc đấu giá. Người khác có quyền được biết số ấy không âm, nhưng bạn không muốn cho họ xem. Vậy bạn tìm bốn cạnh với $n=a^2+b^2+c^2+d^2$ và khóa luôn cả bốn.

![Hình 7. Bốn cạnh đã khóa cho thấy con số trong hộp không âm, và không cho thấy điều gì khác.](figs/07-vi.svg)

Có những ổ khóa làm bằng các số lớn, nhờ đó đứng bên ngoài cũng kiểm tra được các hộp có khớp với nhau không mà chẳng cần mở hộp nào. Tổng các bình phương không bao giờ âm, thế là mọi người yên tâm. Định lý thì cần cho người trung thực. Không có định lý, có thể con số của họ hoàn toàn hợp lệ mà họ không cách nào chứng minh. Với bốn bình phương thì lúc nào cũng chứng minh được.

## Con đường đã đi

![Hình 8. Những chiếc ghế cho ta một bội, và phép xuống thang biến bội ấy thành số nguyên tố.](figs/08-vi.svg)

Làng bảy người nhảy đến nửa đêm. Bà ngồi trên viên gạch của mình, gõ thìa giữ nhịp, và cuối buổi thì Bà hát theo bất cứ điệu nào mà cây vĩ cầm thứ hai đang kéo:

::: {.verse}
**Viên gạch của Bà**

| Một sàn để khách xoay vòng,
| Một sàn cho nhạc thong dong suốt chiều.
| Bánh thơm một chỗ đáng yêu,
| Ghế bà một góc, đủ điều ấm êm.
|
| Ngàn viên gạch nữa chở thêm,
| Bốn sàn vuông vắn, trong đêm đủ rồi.
| Trống đàn cứ việc chơi thôi,
| Còn bà nhắm mắt, lên đồi chiêm bao.
:::

Nhưng khuya hôm ấy, lúc xoa hai đầu gối, bác Rennagrun bắt đầu tính. Bốn sàn là bốn lần quỳ xuống. Nhiều khi có một sàn để trống, còn với làng mười ba người thì trống đến hai. Nếu biết trước xe nào thật sự cần sàn thứ tư thì bác đỡ được bao nhiêu công. Đó là những xe nào?

## Bí mật toán học

> **Hằng đẳng thức Euler.** Với mọi số $a,b,c,d,w,x,y,z$, tích $(a^2+b^2+c^2+d^2)(w^2+x^2+y^2+z^2)$ bằng
> $$\begin{gathered}(aw+bx+cy+dz)^2+(ax-bw+cz-dy)^2\\{}+(ay-bz-cw+dx)^2+(az+by-cx-dw)^2.\end{gathered}$$
>
> **Định lý (Lagrange, 1770).** Với mỗi số nguyên $n\ge0$ tồn tại các số nguyên $a,b,c,d$ sao cho $n=a^2+b^2+c^2+d^2$.
>
> **Số cách biểu diễn (Jacobi).** Gọi $r_4(n)$ là số các bộ $(a,b,c,d)$ có tổng như vậy, có kể thứ tự và dấu. Với $n\ge1$ thì
> $$r_4(n)=8\sum_{d\mid n,\ 4\nmid d}d.$$

Cách đọc các ký hiệu: $\sum$ nghĩa là cộng lại. Dòng ở dưới cho biết cộng những gì: mọi $d$ là ước của $n$ mà không chia hết cho $4$. Với $n=7$, ta được $8\,(1+7)=64$. Bạn có thể kiểm tra: cạnh $2$ có bốn chỗ để đứng, mỗi cạnh trong bốn cạnh có hai dấu, và $4\cdot16=64$. Công thức này không được chứng minh ở đây. Có nó thì sẽ có thêm một chứng minh nữa cho định lý, vì tổng ấy ít nhất bằng $1$.

Giả thiết $p$ là số nguyên tố được dùng ở đâu? Ở hai chỗ. Những chiếc ghế cần giả thiết ấy để không ai cùng nhóm ngồi chung ghế, và phép xuống thang cần nó để $r$ khác $0$. Với hợp số thì hằng đẳng thức Euler ghép các phần lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bốn sàn | Người nhảy, ban nhạc, cái bánh, Bà | Lát mọi xe gạch, bao nhiêu viên cũng được |
| Hằng đẳng thức Euler | Bảng có mười sáu tích | Đưa về các số nguyên tố |
| Hai nhóm khách | Tám khách, bảy ghế | Tìm một bội của $p$ |
| Bội chẵn | Nửa tổng, nửa hiệu | Chia đôi $m$ |
| Bội lẻ | Các số dư gần không nhất | Đổi $m$ lấy một $r$ nhỏ hơn |
| Phép xuống thang | Cầu thang dừng ở $1$ | Biết chắc là sẽ tới nơi |

## Thử nghĩ xem

1. Bạn hãy tự chia đôi $26^2+23^2+1^2+0^2$. Những cạnh nào đi với nhau?
2. Hãy lát $77$ thành bốn sàn, từ $7=4+1+1+1$ và $11=9+1+1+0$ với quy tắc của Euler.
3. Vì sao với hai bình phương thì không xuống thang được cho số nguyên tố $7$?

::: {.answers}
**Lời giải.** 1. Hai cạnh lẻ $23$ và $1$ đi với nhau, hai cạnh chẵn $26$ và $0$ đi với nhau. Ta được $12,11$ và $13,13$, và $144+121+169+169=603$. 2. Với $a,b,c,d=2,1,1,1$ và $w,x,y,z=3,1,1,0$, bốn hàng cho $6+1+1+0=8$, $2-3+0-1=-2$, $2-0-3+1=0$ và $0+1-1-3=-3$. Vậy $64+4+0+9=77$. 3. Vì không bắt đầu được. Với hai bình phương, ta cần một bội $m\cdot7=x^2+y^2$ với $m<7$. Theo truyện 6.3, $7$ sẽ là ước của $x$ và của $y$, khi đó tổng là bội của $49$.
:::

## Ghi chú lịch sử

**Lại một chứng minh bị thất lạc.** Năm 1621, Claude Gaspard Bachet cho in cuốn *Arithmetica* của Diophantus. Ông nhận thấy khi chia một số thành bốn bình phương, Diophantus không nêu điều kiện nào. Từ đó ông đoán rằng không cần điều kiện gì. Fermat có một chứng minh bằng phép xuống thang, ấy là theo lời ông, và ông giữ kín. Euler không làm xong được. Một bài ông viết năm 1751 dừng lại ngay trước đích, với bình phương của các phân số. Năm 1770, Lagrange ở Berlin hoàn tất, nhờ dùng hằng đẳng thức của Euler. Nhân tiện, Bachet còn viết một cuốn sách câu đố, có trò chơi bài và chuyện qua sông. Trong sách không có cái bánh nào.

*Nguồn: MathWorld, "Lagrange's Four-Square Theorem"; Euler Archive, E242; MacTutor, "Bachet" và "Lagrange".*

**Không âm, nhưng là bao nhiêu?** Năm 2003, Helger Lipmaa mô tả cách dùng định lý Lagrange để chứng minh rằng một con số đã khóa không phải là số âm. Ông nghĩ đến việc bỏ phiếu bằng máy tính và các cuộc đấu giá, nơi người ta phải chứng tỏ con số của mình là hợp lệ mà vẫn muốn giữ kín. Muốn vậy phải tìm được bốn bình phương thật nhanh, và bài báo đưa ra một cách làm. Thế là định lý cũ phải chờ hơn hai trăm năm mới có người dùng nó để giữ một bí mật.

*Nguồn: H. Lipmaa, "On Diophantine complexity and statistical zero-knowledge arguments", ePrint 2003/105 (Asiacrypt 2003).*
