---
title: Một gia đình những mũi tên
form: 2
quote: "Sau cửa nào trên hành lang này tôi cũng có chỗ. Vậy mà chưa ai gửi cho tôi lấy một lá thư."
by: "Vector-không, từ tấm thảm chùi chân"
---

Hôm điều tra dân số, Oliver được phát một tấm bìa kẹp giấy và được giao đếm người trong nhà số $3$. Nghe thì dễ lắm. Năm ấy hội đồng thị trấn muốn biết mọi điều về mọi người, kể cả những mũi tên sống trong xưởng của giáo sư Abel.

Ở xưởng, các con số có một hành lang dài, mỗi số một cánh cửa, mỗi cửa một bác gác cổng, và sau mỗi cửa là một nhà. Cuối hành lang đặt một cỗ máy. Mũi tên nào đi qua máy mà dài gấp $\lambda$ lần và không rời đường thẳng của mình thì được ở sau cánh cửa $\lambda$. Mũi tên như vậy gọi là vector riêng, còn $\lambda$ là trị riêng của nó. Cỗ máy hôm ấy là cỗ máy xanh:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Oliver gõ cửa nhà số $3$ và ghi tên $(1;1)$. Cậu quen mũi tên này rồi, vì qua máy thì thành $(3;3)$. Theo sau là $(2;2)$. Rồi đến $(-6;-6)$ đang trồng cây chuối, và một mũi tên tí hon xưng là $(\tfrac12;\tfrac12)$, hỏi xong chưa để còn đi ngủ lại. Đến bữa tối, trong danh sách đã có ba trăm mười hai cái tên, mà trên cầu thang vẫn huỳnh huỵch như thể cả nhà bây giờ mới bắt đầu xuống.

![Hình 1. Ba cánh cửa trong hành lang. Sau cửa số 3 và cửa số 1 là cả một đám đông. Sau cửa số 2 chỉ có tấm thảm chùi chân.](figs/01-vi.svg)

::: {.verse}
**Đếm người ở nhà số Ba**

| Gõ cửa nhà số Ba,
| Hỏi: "Trong này mấy đứa?"
| Có tiếng thưa vọng ra:
| "Đông lắm, còn đông nữa!
|
| Có Một-Một, Hai-Hai,
| Nửa-Nửa, rồi Mười-Mười.
| Ông Trừ-Sáu chân dài
| Lộn đầu xuống mà cười."
|
| Tôi ghi cạn lọ mực,
| Kín sổ, lấn sang tay.
| Tiếng kia cười: "Rõ cực!
| Chỉ một hướng, là đây."
:::

Làm sao đếm được một gia đình không bao giờ hết người? Và tiếng nói sau cánh cửa có đúng không, khi bảo rằng chỉ cần đếm một?

## Ai được ở sau cánh cửa

Bác gác cổng không nhớ mặt ai cả. Bác chỉ có một quy định. Mũi tên $\mathbf v$ được vào cửa $\lambda$ nếu $A\mathbf v=\lambda\mathbf v$, tức là $(A-\lambda I)\mathbf v=\mathbf 0$. Ở đây $I$ là ma trận không thay đổi gì, nên $A-\lambda I$ là ma trận $A$ sau khi mỗi số trên đường chéo chính bị trừ đi $\lambda$. Vậy muốn biết ai ở sau cửa thì không cần gõ. Chỉ cần giải một hệ phương trình.

| Cửa $\lambda$ | Hệ $(A-\lambda I)\mathbf v=\mathbf 0$ | Ai ở đó |
|---:|---|---|
| 3 | $-x+y=0$ và $x-y=0$ | Mọi mũi tên có $y=x$ |
| 1 | $x+y=0$ và $x+y=0$ | Mọi mũi tên có $y=-x$ |
| 2 | $y=0$ và $x=0$ | Chỉ có vector $\mathbf 0$ |

Hàng thứ ba cho thấy điều gì xảy ra khi ta nhầm số. Sau cửa số $2$ không có ai ngoài vector $\mathbf 0$, mà vector $\mathbf 0$ thì bác gác cổng nào cũng cho qua, nên chẳng chứng tỏ được gì. Nếu giải ra chỉ có vector $\mathbf 0$ thì $\lambda$ không phải là trị riêng.

Tất cả các nghiệm gộp lại gọi là **không gian riêng** ứng với $\lambda$, ký hiệu $E_\lambda$. Vector $\mathbf 0$ cũng được tính vào đây, dù bản thân vector ấy không phải là vector riêng. Hãy coi đó là tấm thảm chùi chân trước cửa. Chẳng ai gọi tấm thảm là người trong nhà, nhưng thiếu tấm thảm thì nhà chưa ra nhà, và ta sẽ thấy ngay vì sao.

## Vì sao cả nhà không tản mác

Oliver cứ sợ các mũi tên ở rải rác khắp các xó xỉnh. Đại số thì gọn gàng hơn thế. Lấy hai mũi tên $\mathbf u$ và $\mathbf v$ trong cùng một nhà rồi cộng lại:

$$A(\mathbf u+\mathbf v)=A\mathbf u+A\mathbf v=\lambda\mathbf u+\lambda\mathbf v=\lambda(\mathbf u+\mathbf v)$$

Bước đầu tiên đúng là nhờ cách làm việc của ma trận. Ma trận lấy mỗi cột một phần rồi cộng lại, nên gặp một tổng thì cứ lấy lần lượt phần của từng mũi tên cũng được (xem mục 3.1). Vậy tổng của chúng cũng ở nhà ấy. Nhân một mũi tên với số nào thì kết quả cũng ở nhà ấy, kể cả nhân với $0$ để được vector $\mathbf 0$ nằm trên tấm thảm. Một tập hợp mũi tên có tính chất này là một **không gian**: một đường thẳng qua gốc tọa độ, một mặt phẳng qua gốc tọa độ, hoặc một nhà rộng hơn cùng kiểu. (Nhà không có ai thì chỉ còn tấm thảm.) Không bao giờ có chuyện chỉ được nửa đường thẳng, hay được hai đường thẳng mà thiếu phần nằm giữa chúng.

Nhờ vậy mới đếm được. Không ai đếm nổi số mũi tên, nhưng ta đếm được cần mấy hướng độc lập để đi tới tất cả bọn họ. Con số ấy là **số chiều** (xem mục 5.4). Ở nhà số $3$, một hướng là đủ, vì mũi tên nào trong nhà cũng là một bội của $(1;1)$. Tiếng nói sau cánh cửa đã đúng. Oliver gạch ba trăm mười hai cái tên và ghi vào đó số "1".

## Ngôi nhà rộng bằng cả một mặt phẳng

Cậu đã định ghi sẵn số "1" cho mọi cửa, đỡ được khối công đi lại. Nhưng ngay cạnh hành lang là nhà bếp, và trong bếp có cỗ máy nhào bột. Bỏ cục bột nào vào, máy cũng kéo bột rộng gấp đôi theo mọi hướng trên mặt sàn và cao gấp năm, thành ra bánh bao nhỏ đi vào mà tháp bánh đi ra:

$$B=\begin{pmatrix}2&0&0\\0&2&0\\0&0&5\end{pmatrix}$$

Hai số đầu của mũi tên chạy trên mặt sàn, số thứ ba đi lên cao.

![Hình 2. Khối bột trước và sau khi qua máy. Trên mặt sàn, mũi tên nào cũng dài gấp đôi và không mũi tên nào bị lệch.](figs/02-vi.svg)

Hãy đặt một thanh quế xuống đáy khối bột, quay về hướng nào tùy ý. Thanh quế dài ra gấp đôi mà vẫn chỉ hướng ấy. Vậy ngôi nhà của số $2$ chứa *tất cả* mũi tên trên mặt sàn. Giải phương trình cũng ra như thế: $(B-2I)\mathbf v=\mathbf 0$ chỉ còn đúng một phương trình $3z=0$, còn $x$ và $y$ thì tự do. Không gian riêng này là một mặt phẳng, số chiều là $2$. Mũi tên dựng đứng thì dài gấp $5$, vậy nhà của mũi tên ấy ở sau cửa số $5$, và nhà này là một đường thẳng.

Vậy nhìn hệ phương trình là đọc được số chiều. Mỗi phương trình nói thêm được điều mới thì buộc một ẩn phải tính theo các ẩn khác. Số ẩn còn tự do bằng số ẩn trừ đi số phương trình như thế, ở đây là $3-1=2$.

Cô bé Alice liền cắm một cọng rơm xiên xiên vào khối bột. Cọng rơm là $(1;0;1)$, một bước trên sàn và một bước lên cao. Lúc ra, cọng rơm thành $(2;0;5)$, dốc hơn hẳn. Phần nằm ngang thuộc nhà số $2$, phần đi lên thuộc nhà số $5$, mà hai phần ấy không được kéo như nhau.

![Hình 3. Bên trái, cộng hai mũi tên cùng nhà, tổng vẫn ở trong nhà. Bên phải, hai mũi tên thuộc hai nhà khác nhau, và tổng bị lệch hướng.](figs/03-vi.svg)

Ngoài hành lang cũng vậy. Lấy $(1;1)$ ở nhà số $3$ và $(1;-1)$ ở nhà số $1$. Tổng của chúng là $(2;0)$ đi đến $(4;2)$, thế là đã lệch. **Trong cùng một nhà thì cộng thoải mái. Nhưng nếu lấy ở hai nhà khác nhau, mỗi nhà một mũi tên khác vector $\mathbf 0$, rồi cộng lại, thì tổng chẳng thuộc nhà nào.**

| Cỗ máy | Nhà số | Ai ở đó | Số chiều |
|---|---:|---|---:|
| Cỗ máy xanh $A$ | 3 | Đường thẳng chứa (1; 1) | 1 |
| | 1 | Đường thẳng chứa (1; −1) | 1 |
| Máy nhào bột $B$ | 2 | Cả mặt sàn | 2 |
| | 5 | Đường thẳng đứng | 1 |
| Mọi thứ dài gấp 3 | 3 | Mọi mũi tên trên đời | tất cả |

## Một mặt phẳng không phải mặt sàn

Những gia đình đông không phải lúc nào cũng dễ thấy như thế. Đây là một trò chơi với ba chiếc túi. Trong túi có $x$, $y$ và $z$ đồng xu, túi nào mắc nợ thì tính là số âm. Mỗi lượt, túi nào cũng giữ nguyên số xu của mình và được tặng thêm đúng bằng số xu của cả ba túi cộng lại:

$$C=\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix},\qquad C\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}x\\y\\z\end{pmatrix}+(x+y+z)\begin{pmatrix}1\\1\\1\end{pmatrix}$$

Nếu ba số xu cộng lại bằng $0$ thì quà cũng bằng $0$, và chẳng có gì thay đổi. Vậy mọi mũi tên có $x+y+z=0$ đều ở sau cửa số $1$. Đó là một phương trình cho ba ẩn, nên hai ẩn được tự do, và gia đình này chiếm cả một mặt phẳng. Mặt phẳng ấy nằm chênh chếch trong không gian. Chỉ cần $(1;-1;0)$ và $(1;0;-1)$ là đi được khắp nơi trên đó. Còn nếu ba túi có số xu bằng nhau thì mỗi túi được tặng gấp ba số xu của mình, thành ra có gấp bốn: đường thẳng chứa $(1;1;1)$ ở sau cửa số $4$.

![Hình 4. Cỗ máy ba chiếc túi. Mặt phẳng ứng với trị riêng 1, đường thẳng vuông góc với nó ứng với trị riêng 4.](figs/04-vi.svg)

## Không mũi tên nào có hai địa chỉ

Cuối ngày, Oliver lo mình đã đếm ai đó hai lần. Lo thế là thừa. Nếu $\mathbf v$ vừa ở nhà số $2$ vừa ở nhà số $5$ thì cỗ máy phải biến nó thành $2\mathbf v$ mà cũng phải thành $5\mathbf v$, và chỉ vector $\mathbf 0$ mới làm nổi việc ấy.

Còn hơn thế nữa. Mũi tên của một nhà không bao giờ ghép được từ mũi tên của các nhà khác. Ta nói: các vector riêng ứng với những trị riêng khác nhau thì **độc lập tuyến tính**. Giả sử có ba mũi tên của các nhà số $2$, $3$ và $5$ mà cộng lại bằng vector $\mathbf 0$. (Có khi phải kéo giãn hay co lại từng mũi tên trước đã. Cũng được, vì một bội của mũi tên vẫn ở đúng nhà ấy.) Ta có:

$$\mathbf u+\mathbf v+\mathbf w=\mathbf 0$$

Cho tất cả qua máy. Mũi tên nào cũng được nhân với con số trên cửa nhà mình:

$$2\mathbf u+3\mathbf v+5\mathbf w=\mathbf 0$$

Lấy đẳng thức này trừ đi $5$ lần đẳng thức đầu. Khi ấy $\mathbf w$ biến mất:

$$(2-5)\mathbf u+(3-5)\mathbf v=-3\mathbf u-2\mathbf v=\mathbf 0$$

Làm lại lần nữa với số $3$. Qua máy ta được $-6\mathbf u-6\mathbf v=\mathbf 0$, trừ đi $3$ lần đẳng thức ngay trên thì còn $3\mathbf u=\mathbf 0$. Nhưng $\mathbf u$ khác vector $\mathbf 0$, vậy chuyện này không thể xảy ra. Các trị riêng phải khác nhau, vì khi ấy những thừa số còn lại, như $2-5$, mới không bao giờ bằng $0$.

Từ đó có quy tắc cuối cùng của cuộc điều tra. Nhà nào cũng mang đến những hướng mới của riêng mình, mà không gian $n$ chiều chỉ đủ chỗ cho $n$ hướng độc lập, như Chương 5 đã cho thấy. Vậy số chiều của tất cả các không gian riêng cộng lại không vượt quá $n$. Máy nhào bột dùng hết ba chiều: $2+1$. Cỗ máy xanh dùng hết hai chiều: $1+1$.

## Điều cái đĩa biết

Những ngôi nhà ấy quyết định đồ vật quay thế nào. Vật rắn nào cũng có một ma trận cho biết sức nặng phân bố quanh tâm ra sao. Trục quay nằm dọc theo một vector riêng của ma trận ấy thì vật quay êm. Nếu không, vật lắc lư và giật trục. Vì thế người thợ sửa xe gắn những miếng chì nhỏ lên vành bánh ô tô, để trục bánh xe trở thành một vector riêng.

![Hình 5. Những trục quay êm của một cái đĩa tròn và của một viên gạch có ba cạnh khác nhau.](figs/05-vi.svg)

Cái đĩa tròn quay êm quanh đường thẳng qua tâm và vuông góc với mặt đĩa. Cái đĩa cũng quay êm quanh mọi đường thẳng qua tâm nằm ngay trong mặt đĩa, như đồng xu bị búng cho quay tít, và những đường thẳng ấy làm thành một mặt phẳng. Viên gạch có ba cạnh khác nhau thì chỉ có ba trục quay êm, mỗi trục song song với một cạnh. Còn quả bóng thì trục nào cũng êm. Đếm số chiều, ta được $1+2$ cho cái đĩa, $1+1+1$ cho viên gạch và $3$ cho quả bóng.

## Con đường đã đi

![Hình 6. Từ một con số đến cỡ của gia đình nó.](figs/06-vi.svg)

Oliver nộp lại tấm bìa. Hội đồng chưa bao giờ nhận được bản điều tra nào ngắn như thế. Ở mặt sau, cậu viết:

::: {.verse}
**Báo cáo về dãy hành lang**

| Mũi tên đếm mấy cho cùng,
|     Đếm xem mấy hướng đủ dùng mà thôi.
| Nhà là đường thẳng xa xôi,
|     Là sàn phẳng lặng, hoặc trời mênh mông.
| Cùng nhà, cộng lại thong dong:
|     Tổng về đúng cửa, ở trong nhà này.
| Khác nhà mà cộng, lạ thay,
|     Tổng không địa chỉ, loay hoay ngoài sân.
| Gom bao nhiêu hướng xa gần,
|     Nhiều thì $n$ hướng, có cần đếm thêm?
:::

Có một dòng trong báo cáo làm Alice mất ngủ. Nhà số $3$ có một hướng, nhà số $1$ có một hướng, cộng lại là hai. Mà mặt phẳng cũng chỉ có hai chiều. Vậy mũi tên nào trên mặt phẳng, dù ngoan hay không, cũng phải ghép được từ một mũi tên nhà số $3$ và một mũi tên nhà số $1$. Nếu đúng thế thì cỗ máy còn việc gì để làm nữa?

## Bí mật toán học

> Cho $\lambda$ là một trị riêng của ma trận $A$ cỡ $n\times n$. **Không gian riêng** ứng với $\lambda$ ký hiệu $E_\lambda$, là tập hợp mọi $\mathbf v$ thỏa mãn $A\mathbf v=\lambda\mathbf v$. Đó là một không gian con, tức là cộng hay nhân với một số vẫn không ra khỏi đó. Không gian này chứa vector $\mathbf 0$, và mọi vector khác trong đó đều là vector riêng ứng với $\lambda$.
>
> **Số chiều:** $\dim E_\lambda=n-\operatorname{rank}(A-\lambda I)$, và số này ít nhất bằng $1$. Hạng (rank) là số phương trình nói thêm được điều mới.
>
> **Độc lập:** các vector riêng ứng với những trị riêng khác nhau thì độc lập tuyến tính.
>
> **Đếm chung:** tổng số chiều của mọi không gian riêng của $A$ không vượt quá $n$.

Nhiều sách viết $E_\lambda=N(A-\lambda I)$. Chữ $N$ chỉ không gian nghiệm, còn gọi là hạt nhân của cỗ máy: tất cả những mũi tên bị đưa về vector $\mathbf 0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian riêng | Tất cả những ai ở sau một cánh cửa | Có mọi vector riêng của một số cùng lúc |
| Chỉ ra vector $\mathbf 0$ | Tấm thảm sau cửa số $2$ | Biết rằng $\lambda$ bị nhầm |
| Tổng vẫn ở trong nhà | Những thanh quế trên sàn | Biết gia đình ấy là đường thẳng, mặt phẳng hay lớn hơn |
| Số chiều | Số 1 thay cho 312 cái tên | Đếm một gia đình không bao giờ hết người |
| Cộng người của hai nhà | Cọng rơm cắm xiên | Nhớ rằng tổng như thế bị lệch hướng |
| Độc lập | Từng mũi tên một bị khử đi | Thấy các nhà gộp lại có nhiều nhất $n$ chiều |

## Thử nghĩ xem

1. Trong máy nhào bột, lấy một mũi tên trên sàn cộng một mũi tên thẳng đứng. Khi nào tổng là vector riêng?
2. Bóng giữa trưa ép mọi thứ trong không gian bẹp xuống mặt sàn. Cỗ máy ấy có những nhà nào, mỗi nhà mấy chiều?
3. Một cỗ máy ba hàng có các trị riêng $1$, $2$ và $7$. Mỗi không gian riêng có mấy chiều?

::: {.answers}
**Lời giải.** 1. Chỉ khi đúng một trong hai mũi tên là vector $\mathbf 0$. Nếu có cả hai, phần này dài gấp $2$ còn phần kia dài gấp $5$, nên tổng dốc lên. 2. Sau cửa số $1$ là mặt sàn, vì mũi tên trên sàn chính là bóng của mình. Số chiều là $2$. Sau cửa số $0$ là đường thẳng đứng, một chiều, vì bóng của mũi tên thẳng đứng chỉ là một điểm. 3. Mỗi không gian một chiều. Không gian riêng nào cũng có ít nhất một chiều, mà cộng lại không được quá $3$.
:::

## Ghi chú lịch sử

**Ông bác sĩ đếm trục quay.** Johann Segner học y và làm bác sĩ ở thành phố Debrecen. Ông không thích nghề ấy, và sau mười tám tháng thì quay lại trường đại học. Năm 1735, ông trở thành giáo sư toán đầu tiên của Göttingen, rồi hai mươi năm sau thì chuyển đến Halle. Ở đó, năm 1755, ông in một cuốn sách nhỏ về con quay. Cuốn sách cho thấy vật rắn nào cũng có ít nhất ba trục mà quay quanh thì êm, gọi là các trục quay chính, dù hình thù méo mó đến đâu. Nói theo cách của ta: ma trận mô tả một vật quay bao giờ cũng có đủ vector riêng cho cả ba chiều. Củ khoai tây cũng có ba trục quay êm của nó. Vì sao không vật nào có ít hơn, đó là chuyện của Chương 12, nơi có những ma trận đối xứng.

*Nguồn: MacTutor, "Johann Andreas von Segner"; G. Mingari Scarpello và D. Ritelli, "Motions about a fixed point by hypergeometric functions", arXiv 1705.01160.*
