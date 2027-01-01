---
title: Xưởng thực hành ở phòng bưu kiện
form: 2
quote: "Khách được tự tay thắt nút. Việc gỡ nút xin đợi đến thứ Ba."
by: "Tờ giấy trên cửa phòng bưu kiện"
---

Hôm đón khách, bác gác kho đứng ở cửa thang máy với một xấp nhãn, ai bước ra cũng được bác viết cho một cái. Nhãn của bác ghi *Bác gác kho, một người*. Trên bàn dài có các sợi chỉ, đinh ghim, sáu đồng xu và mấy tấm bưu thiếp, bên cạnh là một thùng các-tông rỗng.

## Phòng thí nghiệm

### 1. Hàng cạnh quay ngược

Năm cạnh đứng thành một hàng, $1,2,3,4,5$. Có người đảo ngược cả hàng, từ cuối lên đầu, và bây giờ hàng ấy là $5,4,3,2,1$. Cạnh nào vẫn giữ sợi chỉ của cạnh ấy. Mỗi chỗ cắt là một lần hai cạnh đứng kề nhau đổi chỗ, và mỗi lần như thế dấu lại đổi, như hôm thứ Năm. Vậy tích ngoài của cả hàng mang dấu cộng hay dấu trừ?

::: {.play #turned-row}
![](figs/01-vi.svg)

**Cộng hay trừ?** Trên màn hình, hãy chọn số cạnh và nói to dấu mà bạn đoán. Rồi bấm *dấu cộng* hoặc *dấu trừ*. Bấm xong, tấm bìa che mới nhấc lên. Bắt đầu với hai cạnh và đi dần đến bảy cạnh.

**Trên giấy.** Viết các số từ $1$ đến $n$ thành một hàng, rồi viết chính các số ấy theo thứ tự ngược lại ở phía dưới, cách xa một chút. Nói to dấu mà bạn đoán. Sau đó nối hai số bằng nhau với nhau, sao cho không có ba đường nào gặp nhau ở cùng một điểm, và đếm số chỗ cắt.
:::

Nhiều người tưởng rằng dấu cộng và dấu trừ sẽ thay nhau đều đặn. Hãy thử vài hàng đã, rồi đọc tiếp.

| Số cạnh trong hàng | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Số chỗ cắt | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 |
| Dấu | − | − | + | + | − | − | + | + |

Các dấu đi thành từng đôi. Muốn biết vì sao, hãy cho thêm một cạnh mới đứng vào cuối hàng. Khi cả hàng quay ngược, cạnh mới phải lên đầu, và nó đi qua mọi cạnh đã có từ trước. Cạnh thứ hai đi qua $1$ cạnh, cạnh thứ ba đi qua $2$, cạnh thứ tư đi qua $3$. Vậy dấu đổi khi thêm cạnh thứ hai, giữ nguyên khi thêm cạnh thứ ba, đổi khi thêm cạnh thứ tư, rồi giữ nguyên khi thêm cạnh thứ năm. Tất cả có $1+2+\cdots+(n-1)=\frac{n(n-1)}2$ chỗ cắt, mỗi cặp cạnh một chỗ.

![Hình 1. Những hàng ba, bốn và năm cạnh, quay ngược bằng cách đổi chỗ các cạnh kề nhau. Mỗi chấm là một chỗ cắt.](figs/02-vi.svg)

### 2. Sáu đồng xu làm thành cái nhãn

Trong không gian bốn chiều, một cái nhãn có sáu số, ở các chỗ $12,13,14,23,24,34$. Hãy tung sáu đồng xu rồi xếp chúng thành hàng theo thứ tự rơi xuống. Mặt ngửa là $1$, mặt sấp là $0$. Thế là bạn có một cái nhãn. Có tấm nào mang nhãn ấy không?

Phép thử hôm thứ Sáu nhìn cái hàng từ ngoài vào trong. Nhân hai đồng ở hai đầu, rồi đồng thứ hai với đồng thứ năm, rồi hai đồng ở giữa. Lấy tích thứ nhất, trừ tích thứ hai, cộng tích thứ ba. Nếu được $0$, và không phải cả sáu đồng đều sấp, thì có một tấm. Sáu đồng sấp là nhãn $0$, mà đó thì không phải là tấm.

Trước khi bắt đầu hãy đoán: tung hai mươi lần thì được mấy cái nhãn có tấm? Rồi hãy tung và ghi lại từng lần.

![Hình 2. Một lần tung. Hai đồng ngoài cùng cho 1, cặp thứ hai cho 1, hai đồng ở giữa cho 0, và phép thử là 1 − 1 + 0 = 0.](figs/03-vi.svg)

Lần tung trong hình là $1,1,0,0,1,1$. Nó qua được phép thử, và đường về hôm thứ Sáu cho hai cạnh $(1,0,0,-1)$ và $(0,1,1,0)$. Hãy tự kiểm tra cả sáu con số.

Trong hai mươi lần tung, chừng mười lần sẽ qua được, đôi khi chỉ bảy hoặc tới mười ba. Ta có thể đếm hết cả $64$ kết quả. Một tích chỉ bằng $1$ khi cả hai đồng đều ngửa, tức là một trong bốn trường hợp, nên nó bằng $0$ trong ba trường hợp. Cả ba tích đều bằng $0$ trong $3\cdot3\cdot3=27$ kết quả. Cũng có khi tích thứ hai triệt tiêu tích thứ nhất còn tích thứ ba bằng $0$, và có $3$ kết quả như thế. Hoặc nó triệt tiêu tích thứ ba còn tích thứ nhất bằng $0$, thêm $3$ kết quả nữa. Trong $33$ kết quả ấy có một lần là sáu đồng sấp. Vậy có $32$ kết quả có tấm, đúng một nửa.

Với sáu con xúc xắc ghi các số từ $1$ đến $6$ thì khó hơn nhiều. Máy tính đã duyệt hết $46\,656$ kết quả, và chỉ có $1040$ kết quả qua được phép thử, khoảng một phần $45$. Bác gác kho ngồi tung xúc xắc suốt một tiếng rồi bảo bây giờ thì bác hiểu cái nhãn trong thang máy rồi.

### 3. Những cái bóng của tấm bưu thiếp

Lấy một tấm bìa dài $15$ xăng-ti-mét, rộng $10$ xăng-ti-mét, dựng nó dựa vào tường, một cạnh dài nằm trên sàn. Chân bìa cách tường $6$ xăng-ti-mét. Khi đó mép trên ở độ cao $8$, vì chiều rộng $10$ là cạnh huyền của một tam giác vuông, và $6^2+8^2=10^2$. Nhìn thẳng từ trên xuống, tấm bìa che một dải sàn $15$ nhân $6$. Nhìn thẳng từ phía trước, nó che một dải tường $15$ nhân $8$. Hai dải ấy là bóng của tấm bìa khi ánh sáng chiếu thẳng góc.

Tấm bìa rộng $150$ xăng-ti-mét vuông. Hai dải rộng $90$ và $120$, cộng lại thành $210$. Vậy phải ghép $90$ với $120$ thế nào cho ra $150$? Hãy thử đã, rồi mới nhìn dòng dưới.

$$90^2+120^2=8100+14400=22500=150^2$$

![Hình 3. Tấm bìa dựa tường, dải của nó trên sàn và dải của nó trên tường.](figs/04-vi.svg)

Trong góc thùng các-tông thì tấm bìa có ba cái bóng. Thùng nên dài và rộng ít nhất $10$ xăng-ti-mét, cao ít nhất $12$ xăng-ti-mét. Ta lấy $3$ xăng-ti-mét làm một đơn vị.

1. Cắt một tấm bìa vuông cạnh $9$ xăng-ti-mét. Cạnh của nó dài $3$ đơn vị và diện tích bằng $9$.
2. Tìm đường thẳng đứng nơi vách trái gặp vách phải. Đánh một dấu trên đường ấy, cao hơn đáy $2$ đơn vị.
3. Đánh dấu thứ hai ở đáy thùng, cách vách trái $1$ đơn vị và cách vách phải $2$ đơn vị.
4. Đặt hai góc kề nhau của tấm bìa vào hai chỗ đã đánh dấu.
5. Xoay tấm bìa quanh cạnh nối hai dấu cho đến khi góc cao nhất cách đáy $4$ đơn vị. Nên nhờ một người giữ bìa trong lúc bạn đo.

![Hình 4. Tấm bìa vuông trong góc thùng, với ba cái bóng 3, 6 và 6. Hướng 1 chạy dọc vách trái, hướng 2 chạy dọc vách phải, hướng 3 đi lên.](figs/05-vi.svg)

Theo các hướng trong Hình 4, hai dấu là $(0,0,2)$ và $(2,1,0)$, còn góc cao nhất là $(1,2,4)$. Vậy tính từ dấu thứ nhất, hai cạnh của tấm bìa đi theo $(1,2,2)$ và $(2,1,-2)$. Quy tắc trong bìa sổ của bác gác kho cho ba cái bóng:

| Bóng trên | Quy tắc | Diện tích |
|---|---|---:|
| đáy thùng | $1\cdot1-2\cdot2=-3$ | 3 |
| vách trái | $1\cdot(-2)-2\cdot2=-6$ | 6 |
| vách phải | $2\cdot(-2)-2\cdot1=-6$ | 6 |

Và $9+36+36=81=9^2$. Bây giờ hãy giữ tấm bìa theo một kiểu khác, đo các góc của nó rồi làm lại từ đầu. Tổng của bạn sẽ lệch $81$ một chút, vì thước và tay người không chính xác tuyệt đối. Nếu lệch nhiều thì hãy đi tìm một dấu trừ bị bỏ quên.

## Câu đố

Mấy câu đầu chỉ cần một cây bút chì. Hai câu cuối thì cần nhiều thời gian hơn.

1. Một tấm có hai cạnh $(1,2)$ và $(3,4)$. Nhãn của nó là gì? Hãy tìm một tấm có cùng nhãn mà cạnh thứ nhất là $(1,0)$.
2. Một hàng $100$ cạnh quay ngược lại. Dấu có đổi không?
3. Gói tấm $35$ rồi đến hộp $124$ vào chung một kiện, đúng theo thứ tự ấy. Trước $e_{12345}$ là dấu gì?
4. Một cái nhãn trong không gian bốn chiều bị rách mất số cuối: $1,2,3,4,5,?$ Nhãn ấy vốn là của một tấm. Hãy tìm số bị mất và tìm hai cạnh.
5. Một tiệm có bốn loại bánh. Có bao nhiêu loại túi ba chiếc? Trong đó có bao nhiêu loại mà ba chiếc đều khác loại nhau?
6. Một máy ép trong không gian ba chiều nhân nhãn của mọi tấm với $4$. Nó nhân chiếc hộp đầy đủ với bao nhiêu? Có hai đáp số.
7. Tính diện tích của tấm có hai cạnh $(1,1,1)$ và $(1,2,3)$ bằng hai cách. Rồi tìm một thanh vuông góc với tấm ấy.
8. Trong thùng các-tông, ba cái bóng cộng lại được $3+6+6=15$ đơn vị, lớn hơn cả tấm bìa. Với một tấm bìa có diện tích $9$, tổng ấy lớn nhất là bao nhiêu?
9. Lấy $\omega=e_{12}+e_{34}+e_{56}$ trong không gian sáu chiều. Tính $\omega\wedge\omega\wedge\omega$. Vì sao kết quả cho thấy $\omega$ không thể là tổng của chỉ hai tấm?

::: {.answers}
**Lời giải.**

1. Nhãn là $1\cdot4-2\cdot3=-2$. Cạnh thứ hai phải có số sau là $-2$, ví dụ $(0,-2)$. Số đầu của nó là bao nhiêu cũng được.
2. Không. Có $\frac{100\cdot99}2=4950$ chỗ cắt, và đó là số chẵn.
3. Trong hàng $3,5,1,2,4$ có năm lần số lớn đứng trước số bé: $3$ trước $1$ và $2$, còn $5$ trước $1$, $2$ và $4$. Vậy là dấu trừ.
4. Phép thử $1\cdot p_{34}-2\cdot5+3\cdot4=0$ cho $p_{34}=-2$. Hai cạnh gọn gàng là $(1,0,-4,-5)$ và $(0,1,2,3)$, và quả thật $(-4)\cdot3-(-5)\cdot2=-2$.
5. Ba chiếc bánh và ba tờ giấy cho $\binom63=20$ loại túi. Có $4$ loại túi mà ba chiếc đều khác nhau, vì chỉ vắng mặt một loại bánh. Có $4$ loại túi mà cả ba chiếc giống nhau, và $12$ loại túi còn lại có đúng hai chiếc giống nhau.
6. Với $8$ hoặc với $-8$. Ta sẽ chỉ ra rằng máy này nhân mọi cạnh với cùng một số $c$. Tấm nào cũng ở lại trong mặt phẳng của nó, nên đường thẳng chung của hai mặt phẳng cũng ở nguyên chỗ cũ. Vậy $e_1,e_2,e_3$ thành $c_1e_1,c_2e_2,c_3e_3$, và $c_1c_2=c_1c_3=c_2c_3=4$. Suy ra cả ba số bằng cùng một số $c$ với $c^2=4$. Với $c=2$, hộp được nhân với $2^3=8$, còn với $c=-2$ thì với $(-2)^3=-8$.
7. Nhãn là $1,2,1$, vậy diện tích bằng $\sqrt{1+4+1}=\sqrt6$. Các tích vô hướng là $3$, $14$ và $6$, và $3\cdot14-6^2=6$. Thanh cần tìm là $(1,-2,1)$.
8. Gọi ba cái bóng là $a,b,c$ với $a^2+b^2+c^2=81$. Khi đó $3\cdot81-(a+b+c)^2=(a-b)^2+(b-c)^2+(a-c)^2$, và số này không bao giờ âm. Vậy tổng lớn nhất là $\sqrt{243}=9\sqrt3$, khoảng $15{,}6$, đạt được khi ba cái bóng bằng nhau. Điều đó có thể xảy ra: thanh vuông góc với tấm bìa phải chĩa theo hướng $(1,1,1)$.
9. Hai tấm giống nhau ghép lại thì được $0$, còn đổi chỗ hai tấm thì dấu không đổi. Chỉ còn lại mỗi thứ tự của ba tấm một lần, nên $\omega\wedge\omega\wedge\omega=6\,e_{123456}$. Với các số thực thì tích này khác $0$. (Trên một chiếc đồng hồ mà $6$ được tính là $0$ thì tích ấy không cho biết gì.) Nếu $\omega$ là tổng của hai tấm thì trong mỗi tích ba thành phần, có một tấm xuất hiện hai lần, và kết quả phải là $0$.
:::

## Sổ tay của cả chương

| Trong tay có | Trên giấy viết | Khi nào phải cẩn thận |
|---|---|---|
| Một tấm có chiều xoay | $u\wedge v$, và trong mặt phẳng thì là diện tích có dấu | Thứ tự ngược lại thì ngược dấu |
| Ngăn cho các kiện có $k$ cạnh | $\Lambda^kV$, có $\binom nk$ loại | Khi $k>n$ thì chỉ có $0$ |
| Máy ép và số nhân của nó | $Tv_1\wedge\cdots\wedge Tv_n=\det T\cdot v_1\wedge\cdots\wedge v_n$ | Chỉ với hộp đầy đủ thì một con số mới đủ |
| Hai kiện gói làm một | $\alpha\wedge\beta=(-1)^{kl}\,\beta\wedge\alpha$ | Với một pha trộn các tấm, có thể $\omega\wedge\omega\neq0$ |
| Tên của một mặt phẳng | Cái nhãn, sai khác một số nhân | Từ bốn cạnh trở lên, có nhãn không có tấm |
| Độ lớn của một tấm | $\sqrt{\det\,(\langle v_i,v_j\rangle)}$, hoặc bình phương các bóng | Cần có tích vô hướng |
| Cái còn thiếu | $\star\alpha$ | Cần thêm cả định hướng |
| Cái túi không có thứ tự | $S^kV$, có $\binom{n+k-1}k$ loại | Từ ba chỗ trở lên, túi và kiện không lấp đầy cái bảng |

::: {.verse}
**Sổ ghi của khách**

| Xoay thử hàng hai cạnh,
| Dấu trừ hiện ra ngay.
| Ba cạnh, vẫn còn trừ,
| Bốn cạnh, cộng về tay.
|
| Một tấm bìa, ba bóng,
| Bình phương rồi cộng vào.
| Đo bìa, bình phương nữa,
| Chẳng lệch một chút nào.
|
| Sáu đồng xu rơi xuống,
| Một nửa thành tấm thôi.
| Bác làm thơ vào sổ,
| Ngẩng lên, khách về rồi.
:::

## Cánh cửa tiếp theo

Khách về hết thì kiện hàng cuối cùng trong ngày mới xuống tới nơi. Đó là một tấm biển bằng thép của Giáo sư Abel, trên nhãn ông ghi: *Không phải để kiểm kê. Xin hãy lắng nghe nó.*

$$\begin{pmatrix}3&0\\4&5\end{pmatrix}$$

Bác gác kho áp tai vào nghe. Alice thì làm việc cô đã làm cả tuần nay, cho một viên gạch lát đi qua. Hai cạnh của nó thành $(3,4)$ và $(0,5)$, còn định thức là $3\cdot5-0\cdot4=15$. Một viên gạch thành mười lăm viên. Rồi Oliver đo hai cạnh mới, và cả hai đều dài $5$. Vậy cạnh nào của viên gạch cũng dài ra gấp $5$ lần, mà $5\cdot5$ lại không bằng $15$, vì tấm mới bị xiên.

![Hình 5. Một viên gạch, và cái mà tấm biển thép biến nó thành. Hai cạnh đều dài 5, còn diện tích bằng 15.](figs/06-vi.svg)

Alice viết lên một cái nhãn: *dài ra gấp 5*. Cô cầm nó trước tấm biển một lúc mà chưa buộc vào. Trong một viên gạch còn nhiều mũi tên khác nữa, đâu chỉ có hai cạnh. Định thức cho biết cả một tấm to ra bao nhiêu lần. Còn từng mũi tên thì sao, mũi tên dài ra nhiều nhất là gấp mấy lần?
