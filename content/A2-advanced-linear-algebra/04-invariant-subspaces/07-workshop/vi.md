---
title: Đóng cửa thật khẽ
form: 2
quote: "Hoan nghênh thí nghiệm. Riêng các vụ nổ xin gõ cửa trước khi vào."
by: "Tấm thiếp trên cửa phòng thí nghiệm"
---

Hai lát bánh đã nằm thế nào, giờ không ai nói được nữa, vì Oliver ăn mất rồi. Thám tử mà ăn vật chứng thì phải làm lại từ đầu với bánh mới. Bà Dunmirra đưa cậu cả một ổ bánh mì, nửa cân bơ cùng chìa khóa phòng thí nghiệm, và dặn nhớ đóng cửa thật khẽ.

Phòng thí nghiệm của Xưởng Tối là một chiếc bàn dài với một ngọn đèn treo bên trên. Trên tường treo những tấm biển đã lạc mất máy. Còn những cỗ máy lạc mất biển thì nghe đồn đứng ở phía trong, nơi ánh đèn không tới. Alice dọn một đầu bàn để trải giấy. Oliver dọn đầu kia để đặt bơ. Trang này kể lại những gì hai bạn đã thử, để bạn cũng làm theo được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: cây bút chì biết xoay

Bạn cần giấy kẻ ô, một cây bút chì để viết và một cây nữa để đặt lên giấy. Hãy vẽ hai trục, ngọn đèn ở chính giữa, tại $(0;\ 0)$. Đặt cây bút chì thứ hai lên giấy sao cho nó đi qua ngọn đèn. Giờ cây bút ấy là một đường thẳng. Xoay bút từ từ quanh ngọn đèn. Sau nửa vòng, bút đã lần lượt trùng với mọi đường thẳng qua đèn.

Trên bàn có năm tấm biển hai hàng. Tấm thứ nhất là tấm biển được đánh bóng trong truyện "Một góc toàn số 0". Tấm thứ hai đã có tủ riêng ở truyện ngay sau đó. Tấm thứ ba là cỗ máy chuyển thùng hàng trong truyện "Vết phấn trên sàn", nhưng chỉ ghi những gì máy làm trên mặt sàn. Máy của hai tấm còn lại đã thất lạc.

| Tấm biển | Hàng thứ nhất | Hàng thứ hai | Đưa $(2;\ 1)$ tới |
|---|---|---|---|
| $A$ | $2\ \ 1$ | $1\ \ 2$ | $(5;\ 4)$ |
| $B$ | $3\ \ 1$ | $-1\ \ 1$ | $(7;\ -1)$ |
| $C$ | $1\ -1$ | $1\ \ 1$ | $(1;\ 3)$ |
| $D$ | $2\ \ 0$ | $0\ \ 2$ | $(4;\ 2)$ |
| $E$ | $1\ \ 2$ | $1\ \ 0$ | $(4;\ 2)$ |

Ở đây $D$ và $E$ cho cùng một kết quả, và $(4;\ 2)$ nằm trên đường thẳng của $(2;\ 1)$. Vậy cả hai đều giữ đường thẳng này. Nhưng nếu vì thế mà cho rằng đó là cùng một cỗ máy thì hơi vội.

Xoay nửa vòng, cây bút lướt qua mọi đường thẳng mà tấm biển giữ. *Mỗi tấm biển có bao nhiêu đường thẳng như thế: không có đường nào, một, hai, hay tất cả?* Hãy viết ra năm lời đoán rồi mới đọc tiếp.

Để thử, bạn không cần thước. Lấy một vết phấn $(x;\ y)$ trên cây bút, và gọi $(p;\ q)$ là kết quả của nó. Hãy tính $xq-yp$. Đây là định thức của hai mũi tên (A1, Chương 7), và ở trang này ta gọi nó là *độ lệch*. Nếu độ lệch bằng 0, kết quả nằm ngay trên đường thẳng. Nếu độ lệch dương, kết quả nằm bên trái cây bút, khi bạn đứng ở ngọn đèn nhìn về phía vết phấn. Nếu độ lệch âm, kết quả nằm bên phải.

Với $A$ và $(2;\ 1)$, độ lệch là $2\cdot4-1\cdot5=3$, nên kết quả nằm bên trái. Với $(1;\ 2)$, vết phấn sang $(4;\ 5)$, độ lệch là $1\cdot5-2\cdot4=-3$, nên kết quả nằm bên phải. Ở đâu đó giữa hai đường thẳng này, kết quả phải đổi từ bên nọ sang bên kia. Đúng lúc ấy nó nằm trên cây bút, và đó là một đường thẳng mà $A$ giữ. Bạn biết là đường nào.

![Hình 1. Độ lệch của tấm biển A khi cây bút xoay nửa vòng, mỗi lần tính cho vết phấn cách đèn 1 đơn vị. Lấy vết phấn ở xa hơn thì đường cong lên cao hơn và xuống sâu hơn, nhưng dấu vẫn thế. Đường cong gặp mức 0 ở góc nào thì A giữ đường thẳng ở góc ấy.](figs/01-vi.svg)

Một đường cong như vậy có thể cắt ngang mức 0, chạm vào mức 0, không bao giờ tới mức 0, hoặc nằm hẳn trên mức 0. Với năm tấm biển này, cả bốn khả năng đều xảy ra. Tấm nào ứng với khả năng nào?

::: {.play #turning-line}
![Hình 2. Tấm biển A và cây bút nằm theo (2; 1). Mũi tên xanh là vết phấn, mũi tên cam là kết quả. Cả hai được thu ngắn theo cùng một tỉ lệ để vừa khung hình.](figs/02-vi.svg)

Làm trên giấy: chỉ cần mười sáu vị trí của cây bút là thấy được. Hãy dùng các vết phấn $(1;\ 0)$, $(3;\ 1)$, $(2;\ 1)$, $(3;\ 2)$, $(1;\ 1)$, $(2;\ 3)$, $(1;\ 2)$, $(1;\ 3)$, rồi $(0;\ 1)$, $(-1;\ 3)$, $(-1;\ 2)$, $(-2;\ 3)$, $(-1;\ 1)$, $(-3;\ 2)$, $(-2;\ 1)$, $(-3;\ 1)$. Tính độ lệch cho từng vết phấn, rồi tìm chỗ bằng 0, hoặc hai vị trí kề nhau có độ lệch trái dấu. Và thêm một câu để nghĩ bên tách trà: có tấm biển nào giữ đúng ba đường thẳng không?
:::

### Thí nghiệm thứ hai: bánh mì phết bơ

Bạn cần hai lát bánh mì nướng hình vuông, mặt trên phết bơ. Đặt hai lát trước mặt giống hệt nhau, rồi cắn mỗi lát đúng một góc, góc trên bên phải. Đừng quên cắn. Mỗi lát sẽ trải qua hai việc. Trái và phải luôn là trái và phải của bạn đang ngồi trước bàn, không phải của lát bánh.

- *Xoay:* xoay lát bánh một phần tư vòng sang trái.
- *Lật:* lật úp như lật một trang sách, bên trái và bên phải đổi chỗ cho nhau.

Lát thứ nhất: xoay trước, lật sau. Lát thứ hai: lật trước, xoay sau. Hai góc bị cắn giờ nằm ở đâu? Hãy đoán trước khi chạm vào bánh, vì sau đó thì chỗ nào cũng dính bơ.

Cả hai lát đều nằm úp mặt bơ xuống. Nhưng ở lát thứ nhất, góc bị cắn lại ở trên bên phải, còn ở lát thứ hai thì ở dưới bên trái. Các con số cũng nói như vậy. Xoay đưa $(x;\ y)$ tới $(-y;\ x)$, lật đưa $(x;\ y)$ tới $(-x;\ y)$. Vậy ở lát thứ nhất, góc $(1;\ 1)$ sang $(-1;\ 1)$ rồi trở về $(1;\ 1)$. Ở lát thứ hai, góc ấy sang $(-1;\ 1)$ rồi xuống $(-1;\ -1)$. Xoay và lật không giao hoán.

![Hình 3. Hai lát bánh và hai thứ tự. Mặt có bơ màu vàng, mặt kia màu nâu.](figs/03-vi.svg)

Nếu không có góc bị cắn, bạn sẽ thấy hai lát bánh vuông, lát nào cũng úp bơ xuống, và cam đoan rằng thứ tự không quan trọng. Lát bánh còn nguyên đều đặn quá, nên không để lộ chỗ khác nhau.

::: {.verse}
**Lát bánh cắn góc**

| Lát này xoay trước, lật sau,
| Lát kia làm ngược, bắt đầu từ đuôi.
| Hai bên úp mặt xuống rồi,
| Ngắm hoài chỉ thấy một đôi bánh lành.
|
| Cắn đi một góc cho rành,
| Làm y như trước mà thành hai nơi.
| Bác đầu bếp thấy, kêu trời:
| "Dạ, vì khoa học, xin mời bác ăn."
:::

Bây giờ bạn hãy điền nốt bảng dưới đây. *Lật dọc* nghĩa là lật qua mép trên, sao cho phía trên và phía dưới đổi chỗ cho nhau.

| Việc thứ nhất | Việc thứ hai | Cuối cùng góc bị cắn ở | Theo thứ tự kia thì ở |
|---|---|---|---|
| xoay một phần tư vòng | lật | trên bên phải | dưới bên trái |
| xoay nửa vòng | lật | ? | ? |
| xoay ba phần tư vòng | lật | ? | ? |
| lật | lật dọc | ? | ? |

Nếu hết bánh, bạn vẫn có thể nhờ truyện cần gạt và tay quay cho biết hàng nào ra hai góc giống nhau. Phép lật có hai không gian riêng. Trên trục đứng, vết phấn nào cũng ở yên, còn trên trục ngang, vết phấn nào cũng sang phía đối diện. Cỗ máy nào giao hoán với phép lật thì phải giữ cả hai trục. Ngược lại, cỗ máy nào giữ cả hai trục thì có tấm biển là ma trận đường chéo, giống như phép lật, nên giao hoán với phép lật. Vậy mỗi lần chỉ cần hỏi: trục đứng và trục ngang có được giữ lại không?

### Thí nghiệm thứ ba: ai được ngồi hàng đầu?

Bạn cần bốn mảnh giấy, mỗi mảnh cho một trong các thanh $\mathbf e_1,\mathbf e_2,\mathbf e_3,\mathbf e_4$. Dưới đây là hai tấm biển bốn hàng:

$$K=\begin{bmatrix}3&0&4&0\\0&2&7&6\\0&0&1&0\\1&0&0&5\end{bmatrix},\qquad L=\begin{bmatrix}1&3&0&-1\\0&4&1&0\\0&0&6&0\\1&0&0&1\end{bmatrix}$$

Mỗi cột cho biết thanh của nó phải nhờ ai để có kết quả. Cột thứ nhất của $K$ có số 3 ở hàng thứ nhất và số 1 ở hàng thứ tư, nên $\mathbf e_1$ nhờ chính mình và $\mathbf e_4$. Hãy ghi lên mỗi mảnh giấy thanh ấy phải nhờ ai. Sau đó xếp các mảnh giấy thành một hàng từ trái sang phải. Đầu bên trái là phía trước. Không thanh nào được phải nhờ một thanh ngồi sau mình, tức là ở bên phải mình. Theo thứ tự như vậy, tấm biển có dạng tam giác trên, và những chiếc tủ lồng được vào nhau.

![Hình 4. Ai nhờ ai trên tấm biển K. Việc mỗi thanh nhờ chính mình không được vẽ.](figs/04-vi.svg)

Trên $K$, phía dưới đường chéo chính chỉ có một số khác 0, số 1 ở góc dưới bên trái. Oliver định tẩy số ấy đi. Như thế là phạm luật, mà cũng không thể dời riêng một con số. Chỉ dời được cả thanh, và thanh đi đâu thì mang cả hàng lẫn cột của mình đi theo.

Có $4\cdot3\cdot2\cdot1=24$ thứ tự. Bạn không cần thử hết. *Hãy tìm một thứ tự cho $K$, rồi một thứ tự cho $L$. Nếu bạn nghĩ rằng không có thứ tự nào, hãy nói vì sao bằng một câu.*

::: {.play #four-rods}
![Hình 5. Tấm biển K với các thanh theo thứ tự ban đầu. Những ô có khung nằm dưới đường chéo chính, và tất cả phải trở thành 0.](figs/05-vi.svg)

Làm trên giấy: dùng các mảnh giấy để chép các số theo thứ tự mới. Số ở hàng của $\mathbf e_i$ và cột của $\mathbf e_j$ vẫn là số cũ, dù hàng và cột ấy bây giờ nằm ở đâu. Sau đó đếm các số khác 0 nằm dưới đường chéo chính.
:::

## Câu đố

1. Một tấm biển có hai hàng $1\ 6$ và $2\ 5$. Hãy viết nó thành tổng của hai tấm biển. Tấm thứ nhất soi qua đường chéo chính thì vẫn y nguyên. Tấm thứ hai soi qua đường chéo chính thì mọi số đổi dấu. Vì sao chỉ có một cách?
2. Một cỗ máy có tấm biển là ma trận đường chéo với các số 1, 2, 3. Máy có bao nhiêu căn phòng, nếu tính cả $\{\mathbf 0\}$ và cả không gian? Còn cỗ máy với các số 1, 1, 2 thì sao?
3. Máy của Alice giữ ba số đầu trong năm số, và đưa hai số còn lại về 0. Máy của Oliver giữ số thứ ba và số thứ tư, và đưa các số khác về 0. Cả hai là phép chiếu. Nếu hai máy làm việc nối tiếp nhau thì thứ tự có quan trọng không? Kết quả có phải là phép chiếu không? Còn tổng của hai tấm biển?
4. Mực đổ lên tấm biển bốn hàng của một phép chiếu. Chỉ còn đọc được đường chéo chính: $\frac34;\ \frac12;\ \frac14;\ \frac12$. Căn phòng mà phép chiếu đưa mọi thứ vào có số chiều bằng bao nhiêu?
5. Một cỗ máy đưa $(x;\ y)$ tới $(y;\ x+y)$. Hãy chứng tỏ rằng nếu chỉ được dùng các số hữu tỉ thì máy không giữ đường thẳng nào qua đèn. Nếu được dùng mọi số thực thì có gì thay đổi?
6. Một tấm biển ba hàng có số 0 trên đường chéo chính và số 1 ở mọi chỗ khác. Hãy tìm một đường thẳng và một mặt phẳng mà máy giữ, rồi tìm mọi trị riêng, không dùng đa thức.
7. Oliver nói: "Với một phép chiếu, hạt nhân và ảnh hợp lại cho cả không gian, và chỉ gặp nhau ở ngọn đèn. Chắc máy nào cũng thế." Hãy thử với tấm biển có hai hàng $1\ {-1}$ và $1\ {-1}$.
8. Một tấm biển có các hàng $2\ 1\ 7\ 8$, rồi $1\ 2\ 5\ 6$, rồi $0\ 0\ 0\ 1$, rồi $0\ 0\ 1\ 0$. Hãy tìm bốn trị riêng và định thức. Bốn số nào bạn không hề dùng đến?
9. Cỗ máy $T$ trên một không gian thực có quy tắc $T^2=I$: sau hai nhịp, mọi thứ trở lại như đầu. Hãy chứng tỏ rằng mỗi vết phấn là tổng của một vết phấn đứng yên và một vết phấn bị đổi dấu. Điều này liên quan gì đến câu 1?

::: {.answers}
**Lời giải.**

1. Tấm thứ nhất có hai hàng $1\ 4$ và $4\ 5$, tấm thứ hai có $0\ 2$ và $-2\ 0$. Các tấm biển thuộc mỗi loại làm thành một căn phòng. Tấm biển nào nằm trong cả hai phòng thì vừa y nguyên vừa đổi dấu, nên toàn số 0. Vậy tổng của hai phòng là tổng trực tiếp, và không tấm biển nào tách được theo hai cách.
2. Tám. Nếu một vết phấn nằm trong phòng thì các phần của nó ứng với những trị riêng khác nhau cũng nằm trong phòng, như ở truyện cần gạt và tay quay. Vậy mỗi căn phòng được sinh ra bởi một số trong ba trục, và có $2\cdot2\cdot2$ cách chọn. Với 1, 1, 2 thì có vô số phòng, vì mọi đường thẳng qua đèn trên mặt sàn đều đứng yên.
3. Thứ tự không quan trọng. Theo thứ tự nào cũng chỉ còn lại số thứ ba, và đó cũng là một phép chiếu. Tổng thì không: số thứ ba bị nhân đôi, nên lần thứ hai vẫn làm thay đổi.
4. Hai. Nếu lấy một cơ sở của ảnh rồi thêm một cơ sở của hạt nhân, tấm biển là ma trận đường chéo. Mỗi thanh của ảnh cho một số 1, mỗi thanh của hạt nhân cho một số 0. Vậy vết bằng số chiều của ảnh, mà vết thì trong cơ sở nào cũng như nhau. Ở đây vết là $\frac34+\frac12+\frac14+\frac12=2$.
5. $(0;\ 1)$ sang $(1;\ 1)$, nên đường thẳng đứng không được giữ. Mọi đường thẳng khác có một vết phấn $(1;\ r)$, và vết phấn này sang $(r;\ 1+r)$. Đường ấy được giữ nếu $1+r=r\cdot r$, cũng tức là $(2r-1)^2=5$. Không số hữu tỉ nào có bình phương bằng 5. Với số thực thì có hai đường, ứng với $r=\frac{1+\sqrt5}2$ và $r=\frac{1-\sqrt5}2$.
6. Mỗi số được thay bằng tổng của hai số kia. Vậy $(1;\ 1;\ 1)$ sang $(2;\ 2;\ 2)$, và đường thẳng của nó được giữ, với hệ số 2. Trên mặt phẳng $x+y+z=0$, tổng của hai số kia đúng bằng số đối của số đang xét, nên ở đó vết phấn nào cũng bị đổi dấu. Các trị riêng là 2, $-1$ và $-1$.
7. $(x;\ y)$ sang $(x-y;\ x-y)$. Vậy ảnh là đường thẳng của $(1;\ 1)$, mà hạt nhân cũng là đường thẳng của $(1;\ 1)$. Hai bên gặp nhau ở nhiều chỗ khác ngoài ngọn đèn, và hợp lại chỉ cho đúng một đường thẳng. Chỉ có phép đếm số chiều là khớp, $1+1=2$.
8. Khối số 0 cho biết hai thanh đầu sinh ra một căn phòng. Trong phòng ấy, máy chạy đúng như tấm biển $A$, trị riêng là 3 và 1. Trên các nan mành là phép đổi chỗ, trị riêng là 1 và $-1$. Định thức là $3\cdot1\cdot1\cdot(-1)=-3$. Các số 7, 8, 5 và 6 không dùng đến lần nào.
9. $\mathbf v=\frac12(\mathbf v+T\mathbf v)+\frac12(\mathbf v-T\mathbf v)$. Vì $T(T\mathbf v)=\mathbf v$, phần thứ nhất đứng yên, phần thứ hai bị đổi dấu. Ở câu 1, các vết phấn là những tấm biển, và $T$ soi tấm biển qua đường chéo chính. Soi hai lần thì không có gì thay đổi.

*Cây bút chì biết xoay.* Độ lệch tại $(x;\ y)$ là $x^2-y^2$ với $A$, $-(x+y)^2$ với $B$, $x^2+y^2$ với $C$, 0 với $D$, và $(x-2y)(x+y)$ với $E$. Vậy $A$ giữ hai đường thẳng, theo $(1;\ 1)$ và $(-1;\ 1)$. $B$ giữ một đường, theo $(-1;\ 1)$. Ở đó đường cong chỉ chạm vào mức 0, và kết quả không bao giờ nằm bên trái. $C$ không giữ đường nào, $D$ giữ tất cả, còn $E$ giữ hai đường, theo $(2;\ 1)$ và $(-1;\ 1)$.

*Ba đường thẳng.* Không tấm biển nào giữ đúng ba đường. Với tấm biển có hai hàng $a\ b$ và $c\ d$, độ lệch là $cx^2+(d-a)xy-by^2$. Nếu $c\ne0$ thì đường nằm ngang không được giữ. Trên mọi đường khác, ta lấy vết phấn có $y=1$, mà phương trình bậc hai thì có nhiều nhất hai nghiệm.

Nếu $c=0$ thì độ lệch là $y\,((d-a)x-by)$. Biểu thức này bằng 0 trên đường nằm ngang và trên nhiều nhất một đường nữa, trừ khi $d=a$ và $b=0$. Trong trường hợp ấy, máy kéo giãn mọi thứ với cùng một hệ số và giữ mọi đường thẳng.

*Bánh mì phết bơ.* Xoay nửa vòng và lật: dưới bên phải, và dưới bên phải. Xoay ba phần tư vòng và lật: dưới bên trái, và trên bên phải. Lật và lật dọc: cả hai lần đều là dưới bên trái. Khi ấy mặt bơ lại ở trên, và hai lần lật gộp lại thành xoay nửa vòng. Xoay nửa vòng giữ mọi đường thẳng, lật dọc giữ cả hai trục, còn xoay ba phần tư vòng thì tráo hai trục cho nhau.

*Ai được ngồi hàng đầu?* Với $K$ chỉ có đúng một thứ tự, $\mathbf e_2,\mathbf e_4,\mathbf e_1,\mathbf e_3$. Chỉ có $\mathbf e_2$ không phải nhờ ai khác, $\mathbf e_4$ nhờ $\mathbf e_2$, $\mathbf e_1$ nhờ $\mathbf e_4$, và $\mathbf e_3$ nhờ $\mathbf e_1$ cùng $\mathbf e_2$. Trên đường chéo chính là 2, 5, 3, 1. Với $L$ thì không có thứ tự nào, vì $\mathbf e_1$ phải nhờ $\mathbf e_4$ mà $\mathbf e_4$ lại phải nhờ $\mathbf e_1$. Hai thanh này cùng sinh ra một căn phòng có số chiều 2, và trong phòng ấy, máy chạy đúng như tấm biển $C$ của thí nghiệm thứ nhất. Chọn những thanh khác cũng vô ích. Theo quy tắc về các khối, đa thức đặc trưng của $L$ có thừa số $x^2-2x+2$ của tấm biển $C$. Thừa số ấy bằng $(x-1)^2+1$ nên không có nghiệm thực. Mà tấm biển tam giác với số thực thì cần một nghiệm thực cho mỗi chỗ trên đường chéo.
:::

## Sổ tay của cả chương

Khi ổ bánh đã hết, Alice chép cả chương vào một trang giấy. Oliver giữ trang giấy cho phẳng, vì thế mà chữ "cờ" có một vết bơ.

| Truyện | Câu hỏi | Viết ra điều gì | Rồi sẽ ra sao | Cẩn thận |
|---|---|---|---|---|
| Ba hành lang | Mỗi chỗ chỉ có một địa chỉ? | $V_1\oplus\dots\oplus V_k$ | Mỗi vector chỉ tách được theo một cách | Ba đường thẳng, cứ hai đường chỉ gặp nhau ở đèn, vẫn có thể hỏng |
| Máy dọn | Lần thứ hai thay đổi gì? | $P^2=P$ | $V=\operatorname{im}P\oplus\ker P$, tường và ray | Hướng đẩy không nhất thiết vuông góc |
| Vết phấn | Được đóng cánh cửa nào? | $T\mathbf u\in U$ với mọi $\mathbf u\in U$ | $T$ là một cỗ máy nhỏ hơn trên $U$ | Một vết phấn tốt chưa phải chứng minh, hãy thử một hệ sinh |
| Tấm biển đánh bóng | Nhìn vào đâu thì thấy căn phòng? | Các thanh của $U$ trước, rồi mới đến các thanh khác | Góc dưới bên trái toàn số 0 | Góc trên bên phải không nhất thiết bằng 0 |
| Những chiếc tủ | Nếu chỉ có một đường thẳng thì sao? | $V_1\subset V_2\subset\dots\subset V_n$, một cờ | Tấm biển dạng tam giác trên | Trên các số thực có thể không có cờ nào |
| Cần gạt và tay quay | Ai làm trước? | $ST=TS$ | Máy này giữ các không gian riêng của máy kia | Một đường thẳng chung chưa đủ |

Dưới bảng, cô ghi điểm chung của cả sáu truyện. Hãy tìm một phần của không gian mà cỗ máy giữ lại, và lấy những thanh đầu tiên từ phần ấy. Khi ấy cỗ máy lớn tách thành những cỗ máy nhỏ hơn, và ta có thể hỏi riêng từng máy.

## Cánh cửa tiếp theo

Tối cuối cùng, bà Dunmirra dẫn hai bạn đến trước Số Tám, cỗ máy tám mặt số. Hôm nọ họ đã gõ vào hai mặt số và tìm ra một bộ phận chỉ lo việc của mình, ít nhất là theo những gì mặt số cho thấy. Giờ họ có thể làm được nhiều hơn hẳn. Họ biết tìm đường thẳng, chọn thanh và xếp thanh theo thứ tự.

Nhưng muốn vậy phải có tấm biển. Bà Dunmirra đã ba lần gửi đơn lên văn phòng để xin. Đến lần thứ ba thì văn phòng trả lời, bằng một tờ hóa đơn tiền dầu đèn.

![Hình 6. Số Tám nhìn từ phía trước: tám mặt số và một nút bấm, mỗi lần bấm là một nhịp.](figs/06-vi.svg)

Oliver ngó ra sau máy tìm tấm biển và thấy một chiếc găng tay. Alice đặt ngón tay lên nút bấm, nhắm mắt lại như bà Dunmirra vẫn làm, bấm một cái rồi lắng nghe. Rồi cô bấm cái nữa. Có bản vẽ thì biết ngay các căn phòng ở đâu. Họ không có bản vẽ, chỉ có một nút bấm cho mỗi nhịp. Cứ bấm nút như thế thì có tìm ra các căn phòng không?
