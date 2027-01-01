---
title: Tủ trong tủ
form: 2
quote: "Xin xếp tủ nhỏ nhất trước. Ai xếp tủ lớn nhất trước thì lát nữa lại phải dỡ ra."
by: "tờ giấy dán trên một chiếc tủ lớn"
---

Những chiếc tủ mới đã được chở đến, mỗi cỗ máy hai chiếc. Oliver đã dùng phấn đánh dấu sẵn chỗ trên tường, cái nọ cạnh cái kia. Một tủ cho thanh thứ nhất, một tủ cho thanh thứ hai, và dù cỗ máy làm gì với thanh trong tủ thì kết quả cũng trở về đúng chiếc tủ ấy. Một cỗ máy đã tháo rời thì phải cất như vậy.

Nhưng người chở hàng đã nhét tủ nhỏ vào trong tủ lớn cho đỡ chật xe, rồi đánh xe đi mất. Oliver thấy thế thật bừa bộn. Bà Dunmirra mở cánh cửa tủ lớn, mở cánh cửa tủ nhỏ, rồi khép cả hai lại.

"Xem cỗ máy trước đã," bà nói. "Rồi ta sẽ biết phải đặt tủ thế nào."

Trên bàn thợ là một cỗ máy có tấm biển:

$$\begin{bmatrix}3&1\\-1&1\end{bmatrix}$$

Có cất được hai thanh của máy trong hai tủ cạnh nhau không? Và nếu không, tủ này nằm gọn trong tủ kia thì có giúp được gì không?

## Chỉ có một đường thẳng

Hai tủ cạnh nhau nghĩa là hai đường thẳng mà máy giữ, mỗi đường giãn theo một số. Các số ấy là trị riêng, tức là nghiệm của đa thức đặc trưng (A1, Chương 8). Ở đây đa thức ấy là

$$(x-3)(x-1)+1=x^2-4x+4=(x-2)^2$$

Vậy chỉ cần xét số 2. Những vết phấn nào được nhân đôi? Với $(x;\ y)$, hàng thứ nhất đòi $3x+y=2x$, tức là $y=-x$, và hàng thứ hai cũng đòi đúng như thế. Đó là một đường thẳng, theo $\mathbf v_1=(1;\ -1)$, và không còn đường nào khác.

Còn một cách nhanh để thấy không thể đặt hai tủ cạnh nhau. Nếu cả hai thanh đều được nhân đôi thì mọi vết phấn cũng được nhân đôi, vì vết phấn nào cũng ghép từ hai thanh ấy. Nhưng $(1;\ 0)$ sang $(3;\ -1)$, mà đó không phải là $(2;\ 0)$.

Vậy là những dấu phấn của Oliver không dùng được. Ta có một thanh tốt là $\mathbf v_1$, còn thanh thứ hai thì không có tủ riêng. Ta cứ lấy thanh gần nhất, $\mathbf v_2=(1;\ 0)$, và đo kết quả bằng hai thanh ấy:

$$(3;\ -1)=1\cdot\mathbf v_1+2\cdot\mathbf v_2$$

Thanh này cũng được nhân đôi, nhưng kết quả phải mượn thêm đồ của chiếc tủ thứ nhất. Tấm biển viết theo hai thanh là

$$\begin{bmatrix}2&1\\0&2\end{bmatrix}$$

![Hình 1. Thanh v1 được nhân đôi trên đường thẳng của mình. Thanh v2 sang hai lần chính mình cộng thêm một v1, nên rời khỏi đường thẳng của mình.](figs/01-vi.svg)

Giờ hãy nhìn lại việc người chở hàng đã làm. Tủ nhỏ đựng $\mathbf v_1$. Tủ lớn đựng $\mathbf v_2$ *và* cả tủ nhỏ. Kết quả của $\mathbf v_2$ mượn thứ gì? Một ít đồ trong tủ nhỏ. Mà tủ nhỏ ở đâu? Ở trong tủ lớn. Vậy thứ gì ở trong tủ lớn, cho máy chạy xong vẫn ở trong tủ lớn, và thứ gì ở trong tủ nhỏ thì vẫn ở trong tủ nhỏ. Chỉ cần có thế. Một thanh được mượn đồ của những tủ nằm bên trong tủ mình, nhưng không bao giờ được mượn của tủ lớn hơn.

![Hình 2. Bên trái là dự định của Oliver, mỗi thanh phải có một đường thẳng riêng. Bên phải là cách người chở hàng để lại: V1 nằm trong V2.](figs/02-vi.svg)

::: {.verse}
**Cách xếp tủ**

| Tủ con xếp trước, một thanh,
| Tủ to xếp cuối, cũng đành đợi lâu.
| Thanh sau mượn được thanh đầu,
| Thanh đầu mà mượn thanh sau: rối bời.
| Xếp xong chiếc nhỏ, khép rồi,
| Bước ra chiếc lớn mà ngồi xếp thêm.
:::

## Ba chiếc tủ

Chuyến hàng thứ hai dành cho một cỗ máy có ba thanh, và lần này có ba chiếc tủ, chiếc nọ trong chiếc kia.

$$\begin{bmatrix}1&1&0\\-1&3&0\\1&-1&2\end{bmatrix}$$

Làm sao biết thanh nào vào tủ nào? Ta bắt đầu từ chiếc nhỏ nhất. Tủ ấy cần một thanh nằm trên đường thẳng mà máy giữ. Cột thứ ba cho biết $(0;\ 0;\ 1)$ sang $(0;\ 0;\ 2)$, vậy thanh ấy là $\mathbf v_1$.

Bây giờ ta đóng chiếc tủ nhỏ nhất lại, dù nó đứng ở đâu, và từ đây không tính đến đồ trong đó nữa. Truyện 4.4 đã chỉ cách làm: hai vết phấn chỉ khác nhau một bội của $\mathbf v_1$ được coi là một, chúng nằm trên cùng một nan mành. Thế là ta không cần để ý đến số thứ ba, và còn lại một cỗ máy nhỏ hơn với hai số đầu:

$$\begin{bmatrix}1&1\\-1&3\end{bmatrix}$$

Cỗ máy này cũng giữ một đường thẳng: $(1;\ 1)$ sang $(2;\ 2)$. Thanh cho tủ giữa có thể là bất kỳ vết phấn nào trên nan ấy, chẳng hạn $\mathbf v_2=(1;\ 1;\ 0)$. Thanh cuối cùng chỉ cần hướng ra ngoài tủ giữa. Ta lấy $\mathbf v_3=(1;\ 0;\ 0)$. Rồi ta hỏi cỗ máy lớn:

| Thanh | Sang | Đo bằng ba thanh | Cần đến |
|---|---|---|---|
| $\mathbf v_1=(0;\ 0;\ 1)$ | $(0;\ 0;\ 2)$ | $2\mathbf v_1$ | tủ nhỏ nhất |
| $\mathbf v_2=(1;\ 1;\ 0)$ | $(2;\ 2;\ 0)$ | $2\mathbf v_2$ | tủ giữa |
| $\mathbf v_3=(1;\ 0;\ 0)$ | $(1;\ -1;\ 1)$ | $\mathbf v_1-\mathbf v_2+2\mathbf v_3$ | tủ lớn nhất |

Kết quả của $\mathbf v_2$ có lẫn thêm một ít $\mathbf v_1$ thì cũng vẫn được phép. Nhưng kết quả của $\mathbf v_1$ thì không được lẫn chút $\mathbf v_2$ nào. Tấm biển viết theo ba thanh là

$$\begin{bmatrix}2&0&1\\0&2&-1\\0&0&2\end{bmatrix}$$

![Hình 3. Lần lượt từng thanh. Mỗi bước tìm một đường thẳng, đóng lại, rồi làm tiếp với cỗ máy còn lại.](figs/03-vi.svg)

Mọi số nằm dưới đường chéo chính đều là 0. Một tấm biển như vậy gọi là *tam giác trên*. Nghĩa là kết quả của thanh thứ $j$ chỉ cần các thanh từ $1$ đến $j$.

Một dãy tủ lồng nhau như thế có tên riêng. Người ta gọi đó là một **cờ**: một điểm, một đường thẳng đi qua điểm, một mặt phẳng chứa đường thẳng, cứ thế cho đến khi được cả không gian. Vẽ ra thì hiểu ngay vì sao. Có chân cờ, có cán cờ, và có lá cờ gắn vào cán.

![Hình 4. Cờ của ba thanh: điểm 0, đường thẳng của v1, mặt phẳng của v1 và v2, và không gian xung quanh. Hình chỉ vẽ một mảnh của mặt phẳng ở một bên đường thẳng, như lá cờ gắn vào cán.](figs/04-vi.svg)

## Trên đường chéo có gì

Tấm biển tam giác rất dễ đọc. Theo quy tắc về các khối ở truyện 4.4, đa thức đặc trưng tách thành các thừa số, mỗi tủ một thừa số $x-t$ ứng với một số $t$ trên đường chéo. Ở đây cả ba đều là $x-2$. Vậy trên đường chéo là các trị riêng, mỗi trị riêng lặp lại đúng bằng số bội của nghiệm ấy. Các số phía trên đường chéo thì tùy vào cách chọn thanh. Giả sử với cỗ máy đầu tiên ta lấy $(2;\ 0)$ làm thanh thứ hai. Kết quả của thanh này là $(6;\ -2)$, tức là $2\mathbf v_1$ cộng hai lần chính thanh ấy, nên ở góc sẽ là số 2 thay cho số 1. Đường chéo thì vẫn như cũ.

## Cỗ máy không giữ đường nào

Công việc đang trôi chảy. Mỗi lần ta tìm một đường thẳng, đóng lại, rồi làm tiếp với cỗ máy nhỏ hơn. Có gì trục trặc được chứ? Chỉ có một điều: đến một bước nào đó, có thể chẳng có đường thẳng nào.

Alice nhớ ra một cỗ máy như thế. Đó là phép quay một phần tư vòng, $(x;\ y)\mapsto(-y;\ x)$. Oliver thử ngay trên sàn: thanh của cậu chỉ đi đâu, cậu bước theo đó. Sau bốn nhịp, cậu đã đi đủ bốn hướng và đứng lại chỗ ban đầu. Chẳng có đường thẳng nào ở yên cả.

![Hình 5. Phép quay một phần tư vòng. Thanh nào cũng bị xoay đi một góc vuông, nên không đường thẳng nào của mặt phẳng ở yên tại chỗ.](figs/05-vi.svg)

Đa thức của máy là $x^2+1$, mà không số thực nào có bình phương bằng $-1$. Nhưng số phức $i$ thì có. Nếu mặt số được phép chỉ số phức thì cỗ máy vẫn giữ một đường thẳng:

$$(1;\ -i)\ \mapsto\ (i;\ 1)=i\cdot(1;\ -i)$$

Được dùng những số nào là câu hỏi về trường, như ở Chương 1. Vì thế cùng một tấm biển có thể có tủ trên trường này mà không có trên trường khác:

| Tấm biển, từng hàng | Đa thức | Trường | Có dạng tam giác? |
|---|---|---|---|
| $3\ 1$, rồi $-1\ 1$ | $(x-2)^2$ | số hữu tỉ | có, với 2 và 2 |
| $0\ 2$, rồi $1\ 0$ | $x^2-2$ | số hữu tỉ | không, chẳng số hữu tỉ nào có bình phương bằng 2 |
| vẫn tấm ấy | $(x-\sqrt2)(x+\sqrt2)$ | số thực | có, với $\sqrt2$ và $-\sqrt2$ |
| $0\ {-1}$, rồi $1\ 0$ | $x^2+1$ | số thực | không |
| vẫn tấm ấy | $(x-i)(x+i)$ | số phức | có, với $i$ và $-i$ |

Khi nào thì làm được đến cùng? Mỗi lần đóng một đường thẳng, ta lấy đi một thừa số $x-\lambda$ của đa thức. Vậy nếu đa thức là tích của những thừa số như thế thì cỗ máy còn lại lúc nào cũng có một thừa số, và nhờ đó có một đường thẳng.

Với số phức thì không bao giờ trục trặc. Trên trường số phức, mọi đa thức bậc ít nhất 1 đều có nghiệm. Đó là định lý cơ bản của đại số. Ở đây ta tạm tin. Lý do có trong sách giáo khoa, ở quyển về vector và số phức (S23, Chương 11). Mỗi nghiệm là một trị riêng, mỗi trị riêng có một đường thẳng, và cỗ máy còn lại lại có một đa thức.

## Tủ cho hai thanh

"Nhưng mặt số của mình làm gì có số phức," Oliver nói. "Sao không đóng hẳn một cái tủ cho hai thanh một lúc?"

Cậu nói trúng phóc. Với cỗ máy chuyển thùng hàng ở truyện 4.3, mặt sàn chính là một chiếc tủ như thế: một mặt phẳng mà máy giữ, dù máy không giữ đường thẳng nào trong đó. Với số thực, ta không bao giờ cần tủ lớn hơn cỡ 2. Muốn thấy vì sao, ta lấy một nghiệm phức $a+bi$ với $b\ne0$ cùng vector của nghiệm ấy, rồi tách vector thành phần thực $\mathbf x$ và phần ảo $\mathbf y$. Khi ấy $T(\mathbf x+i\mathbf y)=(a+bi)(\mathbf x+i\mathbf y)$. Tấm biển của máy chỉ có số thực, nên so phần thực với phần thực, phần ảo với phần ảo, ta được

$$T\mathbf x=a\mathbf x-b\mathbf y,\qquad T\mathbf y=b\mathbf x+a\mathbf y$$

Cả hai kết quả chỉ gồm $\mathbf x$ và $\mathbf y$. Vậy hai phần ấy có chung một căn phòng. Phòng ấy là một mặt phẳng. Nếu $\mathbf x$ và $\mathbf y$ nằm trên cùng một đường thẳng thì máy giữ đường ấy và kéo giãn nó theo một số thực, tức là $b$ bằng 0. Với máy chuyển thùng hàng, nghiệm là $1+i$ và vector là $(1;\ -i;\ 0)$. Hai phần của vector là $(1;\ 0;\ 0)$ và $(0;\ -1;\ 0)$, và chúng sinh ra mặt sàn. Hôm trước hai bạn phải cầm phấn bò khắp sàn, hôm nay mặt sàn ấy hiện ra từ một cái nghiệm.

Rồi ta đóng cả chiếc tủ này lại và làm tiếp. Vậy cỗ máy nào với số thực cũng cất được vào những chiếc tủ lồng nhau, nếu mỗi bước được phép thêm một thanh hoặc hai.

## Con đường đã đi

![Hình 6. Cách tìm bộ tủ cho một cỗ máy với số thực. Sau mỗi vòng, ta lại hỏi cỗ máy nhỏ hơn còn lại. Nếu lần nào cũng trả lời có thì tấm biển là tam giác.](figs/06-vi.svg)

Đến tối, người chở hàng quay lại tìm đôi găng tay bỏ quên và chỉ thấy một chiếc. Ông ngỏ ý kê lại mấy chiếc tủ cho cạnh nhau. Oliver bảo cứ để nguyên như thế. Bà Dunmirra đã cầm sang tờ giấy tiếp theo, một đơn đặt cỗ máy thứ hai để đứng cạnh cỗ máy thứ nhất, trên cùng mặt sàn ấy và cho chính các thanh ấy. Cỗ máy mới có cần bộ tủ riêng không? Hay hai cỗ máy dùng chung một bộ được?

## Bí mật toán học

> Cho $T$ là một toán tử tuyến tính trên không gian $V$ trên trường $F$, với $1\le\dim V=n<\infty$.
>
> Một **cờ** là một dãy $\{\mathbf 0\}=V_0\subset V_1\subset\cdots\subset V_n=V$ với $\dim V_j=j$. Mỗi cơ sở $\mathbf v_1,\dots,\mathbf v_n$ cho một cờ, trong đó $V_j$ là không gian con sinh bởi $j$ vector đầu.
>
> Ma trận của $T$ trong cơ sở ấy là tam giác trên khi và chỉ khi mọi $V_j$ đều bất biến.
>
> **Đưa về dạng tam giác.** Có một cơ sở như vậy khi và chỉ khi đa thức đặc trưng của $T$ là tích các thừa số $x-\lambda$ với mọi $\lambda$ thuộc $F$. Trên $\mathbb C$ thì luôn có. Trên đường chéo là các trị riêng, mỗi trị riêng lặp lại đúng bằng số bội của nghiệm ấy.
>
> **Toán tử thực.** Nếu $F=\mathbb R$ thì luôn có một dãy không gian con bất biến $\{\mathbf 0\}=U_0\subset U_1\subset\cdots\subset U_k=V$, trong đó mỗi số chiều lớn hơn số chiều đứng trước 1 hoặc 2 đơn vị. Vậy $T$ có một không gian con bất biến có số chiều 1 hoặc 2.

Dấu $\subset$ cho biết mỗi không gian nằm trong không gian kế tiếp. $V_j$ là chiếc tủ thứ $j$ cùng mọi tủ nhỏ hơn ở bên trong. Chữ $F$ chỉ trường, tức là những số được phép hiện trên mặt số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cờ | Những chiếc tủ lồng nhau | Để cất một cỗ máy có quá ít đường thẳng |
| Tam giác trên | Mỗi thanh chỉ mượn của các thanh đứng trước | Để đọc ra cờ từ tấm biển |
| Lần lượt từng thanh | Tìm một đường, đóng lại, làm tiếp | Để dựng tấm biển tam giác |
| Đường chéo | Mỗi tủ một trị riêng | Để đọc mọi trị riêng cùng lúc |
| Trường | Phép quay một phần tư vòng cần $i$ | Để biết bước nào cũng có đường thẳng hay không |
| Số chiều 1 hoặc 2 | Tủ cho hai thanh | Cách thay thế khi chỉ có số thực |

## Thử nghĩ xem

1. Một tấm biển có hai hàng $4\ {-1}$ và $1\ 2$. Hãy tìm đường thẳng duy nhất mà cỗ máy này giữ, và một tấm biển tam giác.
2. Cỗ máy vừa đánh bóng ở truyện 4.4, với hai hàng $2\ 1$ và $1\ 2$, giữ hai đường thẳng theo $(1;\ 1)$ và $(1;\ -1)$. Hãy bắt đầu bằng $(1;\ -1)$ và lấy $(0;\ 1)$ làm thanh thứ hai. Trên đường chéo là gì? Nếu bắt đầu bằng $(1;\ 1)$ thì có gì thay đổi?
3. Một tấm biển tam giác có các hàng $5\ 7\ 9$, rồi $0\ {-1}\ 4$, rồi $0\ 0\ 5$. Hãy tìm các trị riêng, định thức và vết mà không cần tính dài.

::: {.answers}
**Lời giải.** 1. Đa thức là $(x-4)(x-2)+1=(x-3)^2$. Đường thẳng ấy theo $(1;\ 1)$, thanh này sang $(3;\ 3)$. Lấy thêm $(1;\ 0)$, thanh này sang $(4;\ 1)=(1;\ 1)+3\cdot(1;\ 0)$, ta được tấm biển có hai hàng $3\ 1$ và $0\ 3$. 2. $(1;\ -1)$ đứng yên, còn $(0;\ 1)$ sang $(1;\ 2)=(1;\ -1)+3\cdot(0;\ 1)$. Trên đường chéo là 1 rồi 3. Nếu bắt đầu bằng $(1;\ 1)$ thì là 3 rồi 1. Thứ tự ấy do ta chọn. 3. Các trị riêng là 5, với bội 2, và $-1$. Định thức là $5\cdot(-1)\cdot5=-25$, còn vết là $5-1+5=9$.
:::

## Ghi chú lịch sử

**Ống nhòm xem kịch.** Với số phức, ta còn chọn được các thanh của tấm biển tam giác đôi một vuông góc. Dạng ấy mang tên Issai Schur, người đã đăng bài báo về nghiệm của các phép thế tuyến tính trên tạp chí Mathematische Annalen năm 1909. Về sau ông dạy ở Berlin. Có giờ giảng khoảng 400 sinh viên đến nghe, và một người phải ngồi cuối giảng đường đã dùng ống nhòm xem kịch để nhìn cho rõ. Năm 1935 ông bị buộc thôi việc, sau khi Đức Quốc xã lên nắm quyền.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Issai Schur", MacTutor, Đại học St Andrews.*

**Ngôi làng dưới đáy hồ.** Vera Kublanovskaya sinh ở Krokino, một làng chài bên hồ Beloye ở nước Nga. Cha mẹ bà sống bằng nghề đánh cá và làm ruộng. Từ năm 1960 đến năm 1962, bà công bố ba bài báo về một phương pháp đưa ma trận đến gần dạng tam giác qua nhiều bước nhỏ. John Francis ở Anh cũng nghiên cứu phương pháp ấy trong cùng những năm đó. Với tên gọi thuật toán QR, phương pháp này trở thành cách phổ biến nhất để tìm mọi trị riêng của một ma trận đầy (không thưa). Ngôi làng thì không còn nữa: người ta đã nâng mực nước hồ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Vera Nikolaevna Kublanovskaya", MacTutor, Đại học St Andrews.*
