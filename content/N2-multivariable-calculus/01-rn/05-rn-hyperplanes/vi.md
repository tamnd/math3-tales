---
title: Cây sào cho cả sườn dốc
form: 2
quote: "Lúc cháu thấy thì cây sào đã nghiêng rồi. Chưa bao giờ làm việc tốt mà cháu được cảm ơn ít đến thế."
by: "Oliver, trong sổ góp ý"
---

Có ai để một cây sào nghiêng ngả giữa tuyết, và Oliver dựng nó lại cho thẳng.

Cậu tiện tay thì làm, như ta vẫn sửa bức tranh treo lệch ở nhà người khác. Alice đã đi trước cùng bà Sevlumma, người vẽ bản đồ, vì hôm ấy bà phải vẽ các sườn dốc phía trên. Buổi trưa họ ngồi uống trà trong nhà gỗ. Bỗng có một chiếc ghế băng chạy ngang cửa sổ, xuôi dốc, trên ghế không có ai. Theo sau nó là chiếc thứ hai.

Trong vùng núi này, mỗi sườn dốc có một cây sào, và có cả một cuốn sổ ghi các sườn dốc. Người giữ sổ không leo trèo làm gì. Ông tới chỗ cây sào, xem nó đứng ra sao, rồi điền một dòng. Sáng hôm ấy ông thấy một cây sào đứng thẳng tắp. Ông ghi rằng sườn này bằng phẳng, và cho đưa lên hai chiếc ghế băng để khách ngồi ngắm cảnh.

Làm sao một cây sào lại nói được cả sườn dốc nằm thế nào? Và Oliver đã nói gì bằng cây sào ấy mà chẳng cần mở miệng?

## Quá nhiều cách nói

Với riêng một sườn dốc, bà Sevlumma đếm bằng mét: bao nhiêu mét sang đông, bao nhiêu mét lên bắc, bao nhiêu mét lên cao. Đếm thì phải bắt đầu từ đâu đó, mà cái lò sưởi và cái giếng đều ở xa. Thế là với sườn dốc này, bà chọn một tảng pho mát. Nó nằm trong căn hầm mà ai đó đã đào vào núi, bên dưới sườn dốc, và vị trí của nó là $(0;0;0)$. Cây sào cắm trong tuyết tại điểm $\mathbf p=(2;1;1)$. Sườn dốc phẳng như một mái nhà và trải ra mọi phía.

Có thể ghi lại một sườn dốc như thế bằng cách nói bắt đầu từ đâu và đi được theo những hướng nào. Bắt đầu ở $\mathbf p$. Mũi tên $\mathbf u=(-2;1;0)$ nằm trong sườn dốc, mũi tên $\mathbf v=(0;1;-1)$ cũng thế. Lấy $s$ lần mũi tên này và $t$ lần mũi tên kia, ta tới được mọi điểm của sườn dốc:

$$\mathbf p+s\,\mathbf u+t\,\mathbf v.$$

Để đi lại thì cách này tốt. Nhưng để ghi sổ thì tệ. Cũng sườn dốc ấy, Alice lại chọn $(-2;2;-1)$ và $(-2;0;1)$, và thế cũng đúng. Oliver hẳn sẽ bắt đầu từ một chỗ khác nữa. Vậy là cho cùng một lớp tuyết, mỗi người ghi một dòng khác nhau, và ông giữ sổ sẽ tin rằng có ba sườn dốc.

Giờ hãy nhìn cây sào. Trước khi Oliver tới, nó đứng vuông góc với mặt tuyết, như chiếc đinh đóng trên mái nhà. Từ $\mathbf p$ tới ngọn sào là mũi tên $\mathbf a=(1;2;2)$, dài $\sqrt{1+4+4}=3$.

![Hình 1. Sườn dốc với cây sào trong không gian, và cũng những điểm ấy trên bản đồ phẳng. Các nét mảnh trên bản đồ nối những điểm cao bằng nhau.](figs/01-vi.svg)

Trong sườn dốc có vô số mũi tên, nhưng chúng có chung một điều: mũi tên nào cũng vuông góc với cây sào. Hai chuyến đi vuông góc với nhau khi tích vô hướng của chúng bằng $0$; điều này ta đã học được ở quán ăn trên ván trượt. Với $\mathbf u$ ta có $-2+2+0=0$, với $\mathbf v$ ta có $0+2-2=0$. Ngược lại, mũi tên nào vuông góc với cây sào thì cũng nằm trong sườn dốc. Lấy thử $(2;-2;1)$, với $2-4+2=0$. Số thứ ba chỉ có thể đến từ $\mathbf v$, nên ta lấy $-1$ lần $\mathbf v$. Số thứ nhất chỉ có thể đến từ $\mathbf u$, nên ta lấy $-1$ lần $\mathbf u$. Cộng lại được $(2;-1;0)+(0;-1;1)=(2;-2;1)$, và số thứ hai tự nó đã khớp. Lần nào nó cũng khớp, vì khi đã có $x$ và $z$ thì $x+2y+2z=0$ chỉ để lại đúng một $y$. Vậy điểm $\mathbf x$ nằm trong sườn dốc khi và chỉ khi đường từ $\mathbf p$ tới $\mathbf x$ vuông góc với cây sào:

$$\mathbf a\cdot(\mathbf x-\mathbf p)=0.$$

Nhân ra rồi chuyển $\mathbf a\cdot\mathbf p=2+2+2=6$ sang vế kia, ta được dòng chữ của cuốn sổ. Trong đó có một cây sào và một con số:

$$x+2y+2z=6.$$

Một vật phẳng cho bởi một phương trình kiểu này gọi là **siêu phẳng**, còn cây sào gọi là **vector pháp tuyến** của nó. Chữ "pháp tuyến" chỉ có nghĩa là đường vuông góc.

## Oliver đã nói gì

Cây sào dài như thế mà đứng thẳng thì là mũi tên $(0;0;3)$. Ở cùng chỗ $(2;1;1)$ ấy, dòng chữ trong sổ bây giờ là $0\cdot x+0\cdot y+3\cdot z=3$, tức là $z=1$. Mũi tên $(0;0;1)$ cũng cho kết quả ấy. Đó là một mặt sàn ở độ cao $1$, phẳng lặng như mặt hồ.

![Hình 2. Sườn dốc cắt đứng, nhìn từ bên cạnh. Bên trái là cây sào lúc đầu, bên phải là cây sào sau khi được Oliver giúp, cùng với mặt đất mà ông giữ sổ đọc ra từ nó.](figs/02-vi.svg)

Ông giữ sổ đọc cây sào không sai chỗ nào, và ông đã ghi đúng điều mà Oliver nói qua cây sào.

::: {.verse}
**Việc tốt**

| Cây sào nghiêng giữa tuyết dày,
| Có anh tốt bụng dựng ngay đàng hoàng.
| Có ông giữ sổ vội vàng:
| "Nơi đây bằng phẳng, xin mang ghế vào."
| Ghế lên từng chiếc, lao đao,
| Cả hai trượt xuống ào ào như bay.
| Sào nghiêng có lý xưa nay,
| Ai qua tốt bụng, chớ xoay làm gì.
:::

Oliver tự mình lên dốc và cắm cây sào lại như cũ. Cậu phải dùng tới cái ê ke của thợ mộc, và mất khá lâu. Ông giữ sổ đứng xem, rồi viết lại dòng chữ.

Được thay đổi gì ở cây sào mà sườn dốc vẫn thế? Oliver giờ đã cẩn thận, và hỏi trước khi làm. Nếu lấy cây sào dài gấp đôi, $(2;4;4)$, thì con số thành $12$, và $2x+4y+4z=12$ gồm đúng những điểm như trước. Nếu cắm sào vào tuyết từ phía bên kia, $(-1;-2;-2)$ với con số $-6$, thì vẫn là sườn dốc ấy. Điều đáng kể là cây sào nằm theo phương nào, chứ nó dài bao nhiêu hay đầu nào ở trên thì không quan trọng. Chỉ có một điều cấm. Cây sào không được là $\mathbf 0$, vì khi đó vế trái ở đâu cũng bằng $0$, và dòng chữ chẳng chọn ra được sườn dốc nào.

Nếu mang cây sào sang một sườn khác mà không xoay nó, thì vế trái giữ nguyên, còn con số thay đổi. Hai sườn ấy song song với nhau. Vậy $\mathbf a$ cho biết sườn dốc nằm thế nào, còn $b=6$ cho biết đó là sườn nào trong tất cả các sườn song song với nhau.

Trên những trang cũ của cuốn sổ, sườn dốc còn được ghi dưới dạng khác, là quy tắc tính độ cao. Giải phương trình mới theo $z$, ta được $z=3-\frac12x-y$: sang đông một mét thì mất nửa mét độ cao, lên bắc một mét thì mất cả mét. Từ quy tắc như thế cũng đọc ra được cây sào. Chuyển mọi thứ về một vế, ta có $-\frac12x-y-z=-3$, với cây sào $(-\frac12;-1;-1)$. Nhân với $-2$ thì được cây sào ta đã biết. Về sau trong tập này, các sườn dốc sẽ cong, và khi ấy một quy tắc phẳng như thế cho biết mặt đất nằm ra sao ở gần một điểm.

## Trời hay đá

Nếu thay tọa độ của một điểm không thuộc sườn dốc vào vế trái thì ta được gì?

| Điểm | $x+2y+2z$ | Trừ đi $6$ | Nằm ở đâu |
|---|---:|---:|---|
| $(0;0;0)$, tảng pho mát | $0$ | $-6$ | trong đá |
| $(1;1;1)$ | $5$ | $-1$ | trong đá |
| $(2;1;1)$, chân sào | $6$ | $0$ | trên mặt tuyết |
| $(3;3;3)$, ngọn sào | $15$ | $9$ | giữa trời |

Nhìn dấu của phần chênh là biết điểm ấy ở phía nào. Ai từ mặt tuyết đi dọc theo cây sào thì cứ hết một chiều dài sào lại cộng thêm $\mathbf a\cdot\mathbf a=9$, vì thế các số lớn hơn nằm ở phía mà cây sào chỉ tới. Cho nên ông giữ sổ đòi mọi cây sào phải chỉ lên trời. Nếu quay ngược cây sào này lại, mọi dấu cũng đổi theo.

Trên ngọn sào, nay đã nghiêng đúng như cũ, có con quạ đưa thư đang đậu. Nó muốn biết từ đó tới mặt tuyết bao xa.

Oliver thả từ ngọn sào xuống một sợi dây buộc hòn đá. Ngay bên dưới con quạ, ở $(3;3)$, tuyết có độ cao $3-1{,}5-3=-1{,}5$, nên sợi dây phải dài $4{,}5$ mét. "Vậy là $4{,}5$," cậu nói. "Thẳng xuống dưới là đường ngắn nhất tới mặt đất. Không tin cứ hỏi quả táo."

Con quạ nhìn dọc theo cây sào mình đang đậu. Cây sào dài $3$.

![Hình 3. Hai đường từ con quạ tới mặt tuyết, nhìn từ bên cạnh. Sợi dây buông thẳng xuống dài 4,5. Cây sào dài 3.](figs/03-vi.svg)

Trên sàn bằng thì Oliver đúng, và ở đó hai đường là một. Trên sườn dốc, đường ngắn nhất là đường vuông góc với sườn dốc. Nhờ những cái bóng trong truyện thứ hai, ta thấy được điều này cho mọi đường cùng một lúc. Lấy một điểm $\mathbf x$ bất kỳ trên mặt tuyết, và mũi tên $\mathbf q-\mathbf x$ từ đó tới con quạ ở $\mathbf q$. Tích vô hướng của mũi tên ấy với cây sào là $\mathbf a\cdot\mathbf q-\mathbf a\cdot\mathbf x=15-6=9$, dù ta lấy điểm nào. Chia cho chiều dài cây sào thì được cái bóng in lên sào, vậy lần nào bóng cũng dài $9/3=3$. Không mũi tên nào ngắn hơn bóng của mình. Chỉ mũi tên nằm dọc theo cây sào mới dài đúng bằng bóng. Vậy khoảng cách là

$$\frac{\lvert\mathbf a\cdot\mathbf q-b\rvert}{\lVert\mathbf a\rVert}=\frac{\lvert15-6\rvert}3=3.$$

Đừng quên chia. Phần chênh $9$ chưa phải là khoảng cách, và với cây sào dài gấp đôi thì nó là $18$. Chia cho $6$, ta lại được $3$.

Trên bản đồ phẳng, với hai con số, siêu phẳng là một đường thẳng. Đường thẳng $y=2x-1$, trong tập N1 là tiếp tuyến của đường cong $y=x^2$ tại $(1;1)$, chính là $2x-y=1$, và cây sào của nó là $(2;-1)$. Hoặc lấy bức tường $3x+4y=12$ và một căn nhà gỗ ở $(4;3)$. Phần chênh là $12+12-12=12$, cây sào $(3;4)$ dài $5$, nên căn nhà cách bức tường $12/5=2{,}4$. Muốn tìm điểm gần nhất trên tường, ta đi từ căn nhà ngược chiều cây sào: $(4;3)-\frac{12}{25}(3;4)=(2{,}56;1{,}08)$.

![Hình 4. Bức tường trên bản đồ phẳng và ba đường từ tường tới căn nhà. Mũi tên màu cam cùng hướng với cây sào (3; 4). Cả ba đường có cùng một cái bóng trên đó, dài 2,4.](figs/04-vi.svg)

## Bốn con la và một điều kiện

Với bốn con số thì chẳng có tuyết, cũng không có cây sào nào để nhìn. Nhưng dòng chữ trong sổ thì vẫn viết được. Gọi $x_1$ đến $x_4$ là các thay đổi: mỗi con la chở nhiều hơn mọi khi bao nhiêu bao, nếu ít hơn thì ghi dấu trừ. Viên hải quan muốn bốn thay đổi ấy cộng lại đúng bằng $2$:

$$x_1+x_2+x_3+x_4=2.$$

Đây cũng là một siêu phẳng, trong $\mathbb R^4$, với vector pháp tuyến $(1;1;1;1)$ dài $2$. Ba con la đầu chở thêm bao nhiêu thì tùy ta chọn, còn số của con thứ tư khi ấy đã được định sẵn. Vậy một điều kiện lấy đi một hướng và để lại ba. Trong $\mathbb R^n$ nó để lại $n-1$.

Các bác đánh la lại định các thay đổi là $(1;2;3;4)$, tổng cộng là $10$. Theo thước của con quạ, kế hoạch nào được phép mà gần kế hoạch này nhất? Phần chênh là $10-2=8$, khoảng cách là $8/2=4$. Ta đi ngược chiều cây sào, mà cây sào này có cùng một số cho mọi con la. Vậy mỗi con bớt đi $2$ bao: $(-1;0;1;2)$. Nếu bớt cả $8$ bao ở con cuối thì kế hoạch mới cách kế hoạch cũ tới $8$.

![Hình 5. Kế hoạch ban đầu, và kế hoạch gần nhất được viên hải quan cho phép. Mỗi con la trong bốn con bớt đi hai bao.](figs/05-vi.svg)

| Ở đâu | Một phương trình là | Còn tự do |
|---|---|---|
| $\mathbb R^2$, bản đồ | một đường thẳng, như bức tường | $1$ hướng |
| $\mathbb R^3$, vùng núi | một mặt phẳng, như sườn dốc | $2$ hướng |
| $\mathbb R^4$, bốn chuyến hàng | mọi kế hoạch có tổng đúng | $3$ hướng |
| $\mathbb R^n$ | một siêu phẳng | $n-1$ hướng |

## Con đường đã đi

![Hình 6. Từ một cây sào trên tuyết tới một điều kiện cho số hướng bất kỳ.](figs/06-vi.svg)

Hai chiếc ghế băng được kê ở chân dốc, ngay tại nơi chúng tự dừng lại. Trên một chiếc ghế, giáo sư Abel để quên một tờ giấy:

::: {.verse}
**Lời cây sào**

| Tôi không chỉ lối ai đi,
| Đường thì nhiều quá, kể gì cho xong.
| Đường nào vuông góc, thong dong
| Đi hoài vẫn ở giữa lòng dốc đây.
| Dốc nằm nghiêng giống thế này
| Có nhiều vô kể, thêm ngay số vào.
| Dưới hầm hay giữa trời cao,
| Muốn đo xa mấy, men sào mà đo.
:::

Giờ họ đã nói được một vật ở đâu, một con đường dài bao nhiêu theo ba cái thước, tấm vải giãn đến mức nào và sườn dốc nằm ra sao. Bà Sevlumma cất bút. Trong bếp nhà bà có bốn chiếc cốc, và trong rương có một chiếc áo thun cũ mà mất đi cũng chẳng ai tiếc. Với chừng ấy thứ, ta có thể tự tìm ra điều gì mà chưa ai kể cho mình?

## Bí mật toán học

> **Siêu phẳng** trong $\mathbb R^n$: với một vector $\mathbf a\ne\mathbf 0$ và một số $b$, đó là tập hợp mọi $\mathbf x$ có $\mathbf a\cdot\mathbf x=b$. Vector $\mathbf a$ gọi là một **vector pháp tuyến** của siêu phẳng.
>
> **Đi qua một điểm:** nếu $\mathbf p$ thuộc siêu phẳng thì $\mathbf x$ thuộc siêu phẳng khi và chỉ khi $\mathbf a\cdot(\mathbf x-\mathbf p)=0$.
>
> **Hai phía:** nơi có $\mathbf a\cdot\mathbf x>b$ là phía mà $\mathbf a$ chỉ tới, nơi có $\mathbf a\cdot\mathbf x<b$ là phía bên kia. Hai phía ấy gọi là hai nửa không gian.
>
> **Khoảng cách** từ điểm $\mathbf q$ đến siêu phẳng: $\dfrac{\lvert\mathbf a\cdot\mathbf q-b\rvert}{\lVert\mathbf a\rVert}$. Điểm gần nhất chỉ có một, gọi là chân đường vuông góc, và đó là $\mathbf q-\dfrac{\mathbf a\cdot\mathbf q-b}{\lVert\mathbf a\rVert^2}\,\mathbf a$.
>
> **Quy tắc độ cao:** $z=c+m_1x+m_2y$ là một siêu phẳng trong $\mathbb R^3$ với vector pháp tuyến $(m_1;m_2;-1)$.

Dấu chấm trong $\mathbf a\cdot\mathbf x$ nghĩa là nhân từng vị trí rồi cộng lại. Siêu phẳng là đường thẳng trong $\mathbb R^2$, là mặt phẳng trong $\mathbb R^3$, còn trong $\mathbb R^n$ nó có số chiều $n-1$, tức là số hướng còn tự do. Trong $c+m_1x+m_2y$, số $c$ là độ cao tại $(0;0)$, còn $m_1$ và $m_2$ cho biết một bước sang đông và một bước lên bắc cộng thêm vào đó bao nhiêu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điểm đầu và các hướng | Mỗi người một dòng cho cùng lớp tuyết | Đi lại trong sườn dốc |
| Vector pháp tuyến | Chiếc đinh trên mái nhà | Ghi một sườn dốc bằng một cây sào |
| Con số $b$ | Mang cây sào đi mà không xoay | Phân biệt các sườn dốc song song |
| Dấu | Trời hay đá | Biết mình ở phía nào |
| Khoảng cách | Con quạ trên ngọn sào | Tìm điểm được phép gần nhất |
| Siêu phẳng | Bốn con la, một tổng | Dùng một điều kiện khi có nhiều hướng |

## Thử nghĩ xem

1. Tảng pho mát ở $(0;0;0)$ cách sườn dốc $x+2y+2z=6$ bao xa, và điểm $(6;1;0)$ nằm ở phía nào?
2. Ông giữ sổ thấy trong sổ có hai dòng: $x+2y+2z=6$ và $-3x-6y-6z=12$. Đó có phải cùng một sườn dốc không?
3. Hai sườn dốc có cây sào là $(1;2;2)$ và $(2;1;-2)$. Bạn nói được gì về hai cây sào, và từ đó biết gì về hai sườn dốc?

::: {.answers}
**Lời giải.** 1. Phần chênh là $-6$, và $6/3=2$. Vậy tảng pho mát cách sườn dốc $2$ mét, dù lớp tuyết ngay trên đầu nó thì cách tới $3$ mét. Với $(6;1;0)$ tổng là $8$, lớn hơn $6$: điểm ấy ở giữa trời. 2. Không. Chia cho $-3$, dòng thứ hai thành $x+2y+2z=-4$. Hai cây sào cùng phương nên hai sườn dốc song song, nhưng đó là hai sườn khác nhau. 3. Tích vô hướng là $2+2-4=0$. Hai cây sào vuông góc với nhau, nên hai sườn dốc cũng gặp nhau theo một góc vuông, như tường và sàn nhà.
:::

## Ghi chú lịch sử

**Cái ê ke của thợ mộc.** Trong tiếng Latinh, *norma* là cái ê ke mà thợ mộc và thợ nề dùng để lấy góc vuông, và chữ ấy cũng chỉ góc vuông và chỉ cái chuẩn để noi theo. Cả hai nghĩa đều đi vào toán học. Chữ "Normal Line" có trong một cuốn sách tiếng Anh về Euclid của Edmund Scarburgh, khoảng năm 1696, và ở đó nó là đường vuông góc; tiếng Việt gọi là pháp tuyến. Nghĩa kia, cái chuẩn để đo, nằm trong chữ "norm" mà ta dịch là chuẩn. Vậy hai từ của chương này, chuẩn cho biết một vật dài bao nhiêu và pháp tuyến đứng vuông góc với nó, đều lấy ra từ cùng một hộp đồ nghề.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor History of Mathematics.*
