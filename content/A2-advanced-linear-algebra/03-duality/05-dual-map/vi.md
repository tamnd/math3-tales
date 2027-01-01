---
title: Dây đai chạy ngược
form: 2
quote: "Đồ thất lạc: một chiếc mũ. Gửi ở lối ra, nhận ở lối vào, sớm hơn chủ nhân mười một phút."
by: "Nhãn trên kệ phòng giữ đồ thất lạc"
---

Cỗ máy hai tay gạt dài hơn người ta tưởng. Sau bức tường là một hành lang, và phải đến tận cuối hành lang mới thấy máy cho ra cái gì. Oliver muốn xem tận mắt. Cậu đi bộ mười lăm phút, tới nơi thì thấy ba chiếc kim và một chiếc đồng hồ bằng đồng. Cậu treo mũ vào một cái móc trên dây đai để gãi đầu. Ở đầu ấy dây đai vòng qua một cái trống: tầng trên chạy từ lối vào tới lối ra, tầng dưới chạy ngược về. Chiếc mũ vòng qua trống rồi biến mất.

Mười lăm phút sau cậu về tới lối vào. Bác ghi số đứng đó, chìa mũ ra cho cậu. Chiếc mũ chỉ đi mất bốn phút. Nhưng Oliver lại nhìn vào quyển sổ. Trong đó có số chỉ của chiếc đồng hồ ở lối ra, đủ cho mọi cú đẩy tối nay, mà bác thì chưa hề rời chỗ.

"Bác chẳng ra đấy bao giờ," bác nói. "Bác đọc ngay ở đây."

Ở đây làm gì có chiếc đồng hồ nào như thế. Vậy bác đọc cái gì?

## Máy cho ra cái gì

Ba chiếc kim ở lối ra tên là $p$, $q$ và $r$. Khi ta đẩy một cú $(x;\ y)$, ba kim dịch đi

$$p=x+y,\qquad q=2y,\qquad r=x$$

Mỗi con số ở lối ra là tổng những bội của các con số ở lối vào. Vậy cỗ máy là một ánh xạ tuyến tính $T$ từ không gian $V$ của các cú đẩy đến không gian $W$ của các vị trí kim. ($W$ này là cả một không gian, không dính gì đến căn phòng hẹp ở câu chuyện trước.) Chiếc đồng hồ ở lối ra đo trên không gian $W$: nhận một vị trí kim, cho ra một con số, nên nó là một phần tử của $W^{*}$. Nó chỉ kim thứ nhất trừ kim thứ ba, $\psi=p-r$ (đọc là "psi").

![Hình 1. Tầng trên của dây đai chở các cú đẩy tới lối ra. Tầng dưới chạy ngược về lối vào, lần này có chiếc mũ treo trên móc.](figs/01-vi.svg)

| Cú đẩy $(x;\ y)$ | Ba kim $(p;\ q;\ r)$ | Đồng hồ ở lối ra $p-r$ |
|---|---|---:|
| $(1;\ 1)$ | $(2;\ 2;\ 1)$ | 1 |
| $(3;\ 0)$ | $(3;\ 0;\ 3)$ | 0 |
| $(2;\ -1)$ | $(1;\ -2;\ 2)$ | $-1$ |

Alice so cột đầu với cột cuối rồi bật cười. Lần nào đồng hồ ở lối ra cũng chỉ đúng phần việc của *tay gạt phải*. Tính ra cũng thấy. Thay $p$ bằng $x+y$, thay $r$ bằng $x$, ta được $p-r=(x+y)-x=y$.

Vậy bác ghi số chẳng cần đi đâu. Bác chỉ cần nhìn tay gạt phải. Chiếc đồng hồ ở lối ra, ghép với cỗ máy đứng trước nó, *chính là* một chiếc đồng hồ ở lối vào: qua máy trước, qua đồng hồ sau, và cuối cùng cú đẩy thành một con số. Người ta viết chiếc đồng hồ mới này là $\psi\circ T$, đọc là "psi sau T". Quy tắc đưa mỗi đồng hồ $\psi$ ở lối ra về đồng hồ $\psi\circ T$ ở lối vào gọi là **ánh xạ đối ngẫu** của $T$, viết là $T'$ (đọc là "T phẩy"):

$$T'(\psi)=\psi\circ T,\qquad T:V\to W,\qquad T':W^{*}\to V^{*}$$

Hãy nhìn các mũi tên. $T$ đưa cú đẩy đi xuôi từ $V$ sang $W$. $T'$ đưa đồng hồ đi ngược từ $W^{*}$ về $V^{*}$.

![Hình 2. Cú đẩy đi từ trái sang phải. Mũi tên dưới là chiếc đồng hồ của lối vào: một bước của nó bằng hai bước của các mũi tên trên.](figs/02-vi.svg)

## Chạy ngược không phải là hoàn lại

Oliver có cách hiểu riêng về tầng dưới của dây đai. "Nó chạy ngược, thế thì nó hoàn lại hết," cậu nói. "Tớ đặt số 1 lên ở lối ra, thế là ở lối vào rơi ra cú đẩy đã sinh ra số 1."

Nhưng là cú đẩy nào? $(1;\ 1)$ làm đồng hồ chỉ 1, mà $(3;\ 1)$ cũng vậy: ba kim đến $(4;\ 2;\ 3)$, và $4-3=1$. Chỉ có số 1 trong tay thì không ai biết đó là cú đẩy nào. Tầng dưới không đưa cú đẩy nào về, chỉ đưa về một câu hỏi. Ở lối ra, câu hỏi là "$p-r$ bằng bao nhiêu?", về đến lối vào thì thành "$y$ bằng bao nhiêu?". Với cú đẩy nào hai câu ấy cũng có chung một câu trả lời.

::: {.verse}
**Hai tầng dây đai**

| Tầng trên chở cú đẩy đi,
| Tầng kia chẳng trả cú gì về đây.
| Chỉ còn câu hỏi về ngay,
| Hỏi đầu kia, đáp ở tay gạt này.
:::

## Tấm biển đọc từ bên trái

Cỗ máy có một tấm biển, tức là ma trận $A$ với mỗi kim một hàng. Đồng hồ $\psi=p-r$ là hàng $(1\ \ 0\ \ {-1})$. Trong $\psi\circ T$, hàng này nhân với tấm biển, và phép nhân ấy làm được từ trước khi có cú đẩy nào:

$$\begin{pmatrix}1&0&-1\end{pmatrix}\begin{pmatrix}1&1\\0&2\\1&0\end{pmatrix}=\begin{pmatrix}0&1\end{pmatrix}$$

Hàng $(0\ \ 1)$ chính là đồng hồ $y$. Bác ghi số gọi việc này là "đưa đồng hồ về nhà", và với mỗi chiếc bác chỉ làm một lần. Từ đó trở đi bác chỉ cần hai tay gạt.

| Đồng hồ ở lối ra | Hàng | Về nhà thành |
|---|---|---|
| $p$ | $(1\ \ 0\ \ 0)$ | $x+y$, hàng $(1\ \ 1)$ |
| $q$ | $(0\ \ 1\ \ 0)$ | $2y$, hàng $(0\ \ 2)$ |
| $r$ | $(0\ \ 0\ \ 1)$ | $x$, hàng $(1\ \ 0)$ |
| $p-r$ | $(1\ \ 0\ \ {-1})$ | $y$, hàng $(0\ \ 1)$ |

Ba chiếc đơn giản nhất về nhà thành ba hàng của tấm biển. Còn $p-r$ về nhà thành hàng thứ nhất trừ hàng thứ ba. Vậy bản thân $T'$ cũng tuyến tính: tổng về thành tổng, bội về thành bội. Thế thì $T'$ cũng có tấm biển của mình. Trên tấm biển của một ánh xạ, các ảnh được viết thành cột. Vì vậy ta phải viết các hàng của $A$ thành cột, và được **ma trận chuyển vị** $A^{\mathsf T}$:

$$A=\begin{pmatrix}1&1\\0&2\\1&0\end{pmatrix},\qquad A^{\mathsf T}=\begin{pmatrix}1&0&1\\1&2&0\end{pmatrix}$$

![Hình 3. Số 2 trên hai tấm biển là cùng một số chỉ: kim q đi được bao xa khi tay gạt phải nhích một nấc.](figs/03-vi.svg)

Trong bài tập ở trường, chuyển vị giống như một trò chơi: lật nghiêng cái bảng, chẳng ai biết để làm gì. Lý do nằm ở đây. Mỗi con số trên tấm biển thuộc về một tay gạt và một chiếc kim. Ai đi từ phía tay gạt thì gặp nó trong cột của tay gạt ấy. Ai mang đồng hồ về nhà thì gặp nó trong hàng của chiếc kim ấy. Điều này đúng với mọi cơ sở của $V$ và mọi cơ sở của $W$, miễn là phía đồng hồ ta dùng các cơ sở đối ngẫu.

## Hai cỗ máy nối nhau

Sau lối ra còn cỗ máy thứ hai, $S$. Nó nhận vị trí của ba kim và làm hai kim khác dịch chuyển, $s=p+q+r$ và $t=q$. Ở cuối treo đồng hồ $s-t$. Về đến tay gạt thì nó là đồng hồ nào?

Ta đi về từng bước một. Trước hết qua $S$: $s-t=(p+q+r)-q=p+r$. Rồi qua $T$: $p+r=(x+y)+x=2x+y$. Để kiểm tra, ta có thể nối hai máy trước đã. Cả hai cùng nhau cho $s=2x+3y$ và $t=2y$, và $s-t$ lại bằng $2x+y$.

![Hình 4. Cú đẩy đi qua T trước, qua S sau. Đồng hồ về nhà qua S trước, qua T sau.](figs/04-vi.svg)

Trên đường về, cỗ máy cuối lại gặp trước tiên, chuyến đi nào mà chẳng vậy. Hai máy nối nhau viết là $ST$, $T$ trước rồi đến $S$, nên

$$(ST)'=T'S'$$

Với tấm biển $B$ của $S$ và $A$ của $T$, đó là quy tắc quen thuộc $(BA)^{\mathsf T}=A^{\mathsf T}B^{\mathsf T}$. Nhiều người đã phải học thuộc lòng quy tắc này. Ở đây ta thấy nó từ đâu mà ra.

## Những chiếc đồng hồ về tay không

Không phải chiếc nào cũng mang được gì về. Lấy $2p-q-2r$. Ở lối vào nó là $2(x+y)-2y-2x=0$, một chiếc đồng hồ bị đóng đinh ở số 0. Bản thân chiếc đồng hồ chẳng hỏng hóc gì. Nếu có ai lấy tay đẩy riêng kim thứ ba tới $(0;\ 0;\ 1)$ thì nó chỉ $-2$. Nhưng không cú đẩy nào làm được thế. Vị trí của ba kim tạo thành một không gian ba chiều, mà hai tay gạt chỉ với tới một mặt phẳng trong đó, là ảnh của $T$.

![Hình 5. Những vị trí mà cú đẩy với tới tạo thành một mặt phẳng. Đồng hồ 2p − q − 2r chỉ 0 trên cả mặt phẳng. Vị trí (0; 0; 1) nằm ngoài, và ở đó đồng hồ chỉ −2.](figs/05-vi.svg)

Một chiếc đồng hồ về nhà thành 0 khi và chỉ khi nó chỉ 0 ở mọi vị trí mà cú đẩy với tới được. Danh sách này ta đã biết từ câu chuyện trước. Đó là linh hóa tử của một căn phòng, và lần này căn phòng là ảnh:

$$\ker T'=(\operatorname{im}T)^0$$

Vậy đứng ở lối vào cũng biết được ở lối ra có chỗ nào ngoài tầm với hay không. Nếu các cú đẩy với tới toàn bộ $W$ thì chỉ chiếc bị đóng đinh mới về nhà thành 0. Nếu còn sót một vị trí thì có một đồng hồ chỉ 0 trên ảnh mà không chỉ 0 ở vị trí ấy, và chiếc này về nhà thành 0. Nói gọn: $T$ là toàn ánh khi và chỉ khi $T'$ không làm mất chiếc đồng hồ nào.

## Diện tích dưới độ dốc

Cỗ máy cũng có thể làm việc với đa thức. $D$ nhận độ cao $h$ của một con đường, một đa thức bậc nhiều nhất là 2, và cho ra độ dốc, tức là đạo hàm. Với con đường $h=t^2+3t$ thì độ dốc là $2t+3$.

Ở lối ra treo một chiếc đồng hồ đo diện tích phía dưới độ dốc, từ $t=0$ đến $t=1$. Trên đoạn ấy độ dốc tăng đều từ 3 lên 5. Diện tích ấy bằng diện tích hình chữ nhật rộng 1 và cao 4, tức là cao bằng độ dốc ở chính giữa, vậy bằng 4. Còn ở lối vào, đối với chính con đường, chiếc đồng hồ này là gì? Lấy $h=at^2+bt+c$. Độ dốc $2at+b$ đi từ $b$ tới $2a+b$, ở chính giữa là $a+b$, và số đó bằng $h(1)-h(0)$. Đồng hồ "diện tích" về nhà thành đồng hồ "độ cao ở cuối trừ độ cao ở đầu".

![Hình 6. Bên trái: con đường lên từ 0 tới 4. Bên phải: diện tích phía dưới độ dốc bằng 4.](figs/06-vi.svg)

Điều này không chỉ đúng với những con đường ấy. Đó là định lý cơ bản của giải tích, và ở đây nó là một câu về chiếc đồng hồ trên đường về nhà.

## Một nghìn tay gạt

Một chương trình học máy có rất nhiều tay gạt, và ở cuối có một đồng hồ cho biết câu trả lời sai đến mức nào. Nên vặn tay gạt nào, vặn bao nhiêu? Ta có thể thử riêng từng tay gạt. Hoặc ta đưa đồng hồ về nhà một lần, và hàng của nó ở lối vào có sẵn một con số cho mỗi tay gạt. Với $\psi$ thì hàng ấy là $(0\ \ 1)$: tay gạt phải nhích thêm một nấc thì số chỉ tăng 1, còn tay gạt trái chẳng làm thay đổi gì. Các con số trong hàng dài kia cũng vậy, chúng cho biết mỗi tay gạt tác động đến sai số mạnh yếu ra sao và theo hướng nào. Thế là mỗi tay gạt được vặn một chút ngược với dấu của con số, số càng lớn thì vặn càng nhiều.

Giả sử giữa tay gạt và đồng hồ có hai tấm biển, mỗi tấm 1.000 hàng và 1.000 cột. Một hàng nhân với một tấm biển như thế tốn một triệu phép nhân, còn hai tấm biển nhân với nhau tốn một tỉ.

| Thứ tự làm | Số phép nhân |
|---|---:|
| đưa đồng hồ qua $B$, rồi qua $A$ | 2.000.000 |
| tính $BA$ trước, rồi mới đến đồng hồ | 1.001.000.000 |

Các bước của một chương trình thật thì không tuyến tính. Nhưng khi tay gạt chỉ nhích rất ít, mỗi bước gần như một ánh xạ tuyến tính, và trên đường về đồng hồ đi qua chính những ánh xạ ấy. Phương pháp này gọi là lan truyền ngược. Các mô hình ngôn ngữ lớn được huấn luyện bằng cách đó.

## Con đường đã đi

![Hình 7. Từ chiếc mũ ở tầng dưới dây đai đến một ánh xạ đi theo chiều kia.](figs/07-vi.svg)

Giờ thứ gì ngại xách, Oliver đều thả lên dây đai cho chạy về. Phòng giữ đồ thất lạc đã phải nhờ cậu viết tên vào găng tay.

::: {.verse}
**Đồ thất lạc**

| Một găng, một mũ, một thìa,
| Theo dây về cửa, bác chìa trả ngay.
| Còn bao cú đẩy trưa nay
| Ra đi một mạch, từ rày biệt tăm.
:::

Tấm biển của một cỗ máy treo trong một ô trổ thủng qua tường, nên nhìn được từ cả hai phía. Oliver đứng trước tường, đếm xem có bao nhiêu cột nói lên điều mới. Bác ghi số đứng sau tường, đếm các hàng, tức là những đồng hồ về nhà. Hai người chẳng hề hẹn nhau điều gì. Liệu họ có đếm ra cùng một con số không?

## Bí mật toán học

> **Ánh xạ đối ngẫu.** Cho $T:V\to W$ là một ánh xạ tuyến tính giữa hai không gian vector trên $F$. Ánh xạ đối ngẫu của nó là $T':W^{*}\to V^{*}$ với $T'(\psi)=\psi\circ T$. Ánh xạ này tuyến tính.
>
> **Ma trận.** Nếu $V$, $W$ hữu hạn chiều và $T$ có ma trận $A$ theo một cơ sở của $V$ và một cơ sở của $W$, thì $T'$ có ma trận $A^{\mathsf T}$ theo hai cơ sở đối ngẫu.
>
> **Hai ánh xạ.** Với $T:U\to V$ và $S:V\to W$ ta có $(ST)'=T'S'$. Nếu $T$ là một đẳng cấu thì $T'$ cũng vậy, và $(T^{-1})'=(T')^{-1}$.
>
> **Cái bị mất.** Với mọi số chiều, $\ker T'=(\operatorname{im}T)^0$. Vậy $T$ là toàn ánh khi và chỉ khi $\ker T'=\{0\}$.

$\psi\circ T$ đọc từ phải sang trái: $T$ trước, $\psi$ sau. Dấu phẩy trong $T'$ không liên quan gì đến đạo hàm. Nhiều sách viết ánh xạ đối ngẫu là $T^{*}$ hoặc $T^{t}$. Trong tập này, dấu sao được dành cho một ánh xạ khác ở Chương 8.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ánh xạ đối ngẫu $T'$ | Đồng hồ ở lối ra, đọc ở tay gạt | Trả lời ngay ở đầu một câu hỏi về cuối |
| Chạy ngược không phải là hoàn lại | Câu hỏi về nhà, cú đẩy thì không | Để khỏi nhầm $T'$ với ánh xạ ngược của $T$ |
| Ma trận chuyển vị | Một con số, gặp từ hai phía | Đưa đồng hồ về nhà bằng phép tính |
| $(ST)'=T'S'$ | Về nhà qua căn phòng cuối trước tiên | Đi ngược qua nhiều bước |
| $\ker T'=(\operatorname{im}T)^0$ | $2p-q-2r$ về nhà thành 0 | Thấy được chỗ cú đẩy không với tới |
| Lan truyền ngược | Một chuyến về cho một nghìn tay gạt | Huấn luyện các chương trình học máy |

## Thử nghĩ xem

1. Từ $(x;\ y)$ một cỗ máy làm ra $(2x-y;\ x+3y)$, và đồng hồ ở lối ra chỉ tổng của hai số. Ở lối vào nó là đồng hồ nào? Hãy kiểm tra bằng cú đẩy $(1;\ 1)$.
2. Ma trận $A$ có 3 hàng và 5 cột. Cỗ máy có bao nhiêu tay gạt, bao nhiêu kim? Một hàng ở lối ra dài bao nhiêu, và khi về nhà thì dài bao nhiêu?
3. Từ $(x;\ y)$ một cỗ máy làm ra $(x+y;\ 2x+2y)$. Hãy tìm một đồng hồ ở lối ra không bị đóng đinh mà về nhà thành 0. Nó cho biết điều gì về cỗ máy?

::: {.answers}
**Lời giải.** 1. $(2x-y)+(x+3y)=3x+2y$. Với $(1;\ 1)$ máy cho $(1;\ 4)$, tổng là 5, và $3+2=5$. 2. Máy có 5 tay gạt và 3 kim. Ở lối ra một hàng có 3 số, về tới lối vào thì có 5 số. 3. Hai lần kim thứ nhất trừ kim thứ hai: $2(x+y)-(2x+2y)=0$. Vậy cỗ máy không phải là toàn ánh. Nó chỉ với tới những vị trí có số thứ hai gấp đôi số thứ nhất.
:::

## Ghi chú lịch sử

**Một buổi chiều trong công viên.** Khó nói ai là người đầu tiên nghĩ ra cách đưa một chiếc đồng hồ ngược về qua cả một phép tính dài, vì nhiều người cùng nghĩ ra. Ông Seppo Linnainmaa, người Phần Lan, kể rằng ý ấy đến với ông năm 1970, vào một buổi chiều nắng trong một công viên ở Copenhagen. Ông muốn biết những sai số làm tròn nhỏ của máy tính dồn lại thế nào trong kết quả, nên mỗi bước tính là một tay gạt của ông. Nhà toán học Andreas Griewank, người sưu tầm những chuyện như thế, cho biết Gerardi Ostrowski đã dùng ý này sớm hơn chừng năm năm, trong ngành hóa công nghiệp. Cả hai đều không nghĩ đến những chương trình học máy.

*Nguồn: Andreas Griewank, "Who Invented the Reverse Mode of Differentiation?", Documenta Mathematica, Extra Volume ISMP, 2012.*

**Cái bảng lật nghiêng.** Năm 1858 Arthur Cayley viết một bài dài về ma trận, trong đó có cụm từ "transposed matrix", tức là ma trận chuyển vị. Một câu trong bài nói rằng một ma trận ghép với ma trận chuyển vị của nó thì cho một ma trận đối xứng, nghĩa là lật nghiêng vẫn như cũ. Danh từ ngắn gọn "transpose" thì trẻ hơn nhiều. Các từ điển lịch sử ghi năm 1937, trong một cuốn sách đại số của A. A. Albert, với một câu nghe như câu đố: mọi ma trận vuông đều đồng dạng với chuyển vị của nó. Với Cayley, từ ấy chỉ một cái bảng đã đổi chỗ hàng và cột. Coi cái bảng ấy là của một ánh xạ riêng, đi giữa các không gian phiếm hàm, là cách nhìn của người đời sau.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ T.*
