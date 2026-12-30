---
title: Con đường bị tính tiền hai lần
form: 2
---

Hai ông đại sứ mắc kẹt ở cửa tiệm của bác Edmund. Không ông nào chịu vào sau, nên hai ông cùng vào một lúc, và bây giờ giáo sư Abel phải đẩy từ ngoài phố, còn Oliver với Alice kéo từ trong nhà. Hai ông bật vào nghe như tiếng mở nút chai, rồi cúi chào nhau, tỏ ra là chưa có chuyện gì.

Một ông đến từ nước Bằng. Nước ấy phẳng như mặt bàn, trải ra mãi về đông tây nam bắc. Ông kia đến từ nước Dốc. Nước ấy dựng đứng như bức tường, cũng kéo dài mãi, lên trên, xuống dưới, và dọc theo chân tường. Hai nước giáp nhau, và chỗ giáp nhau là một con đường.

Mỗi ông có một danh sách gồm hai chiếc chìa. Với hai chiếc ấy, chốt đồng đi được đến mọi chỗ trong nước của ông, và không đến chỗ nào khác. Nay hai nước muốn mua chung một bộ chìa, nhưng phải là bộ ít chìa nhất. Hai với hai là bốn, bác Edmund ghi số bốn. Ghi xong bác liếc lên bảng giá của chính mình. Trên đó viết rằng cả một vũ trụ, với mọi thứ trong ấy, chỉ mất ba chiếc. Hai nước cần chung bao nhiêu chìa?

## Hai nước, một con đường

Ta cho cái chốt xuất phát từ một hòn đá trên đường. Số thứ nhất cho biết nó đi dọc đường về phía đông bao xa, số thứ hai là lên phía bắc bao xa, số thứ ba là lên cao bao nhiêu. Khi đó nước Bằng $U$ gồm mọi chỗ $(x,y,0)$, nước Dốc $W$ gồm mọi chỗ $(x,0,z)$. Cả hai đều là mặt phẳng đi qua hòn đá.

![Hình 1. Nước Bằng nằm, nước Dốc đứng. Con đường thuộc cả hai nước.](figs/01-vi.svg)

Con đường gồm các chỗ $(x,0,0)$. Nó nằm trong $U$ và cũng nằm trong $W$. Phần nằm trong cả hai không gian gọi là **giao** của chúng, viết là $U\cap W$. Giao lại là một không gian. Hai vector đã nằm trong cả $U$ lẫn $W$ thì tổ hợp của chúng không ra khỏi nước nào được, nên cũng nằm trong cả hai. Vector không, tức hòn đá, lúc nào cũng có mặt ở đó. Hai nước chẳng có gì chung thì ít ra cũng chung nhau hòn đá ấy.

Nhìn danh sách thì hai ông đại sứ không thấy con đường đâu. Bây giờ cả hai cùng thấy, và ông nào cũng giảng giải rằng đường ấy xưa nay là của nước mình. Thật ra cả hai ông đều đúng.

::: {.verse}
**Con đường của ai**

| Nước Bằng nói: "Của tôi!
| Đường nằm trên đất phẳng."
| Nước Dốc cãi: "Thôi thôi,
| Đường ngay chân núi thẳng."
|
| Bác Edmund cộng sổ:
| Hai với hai là tư.
| Con đường tính hai chỗ,
| Thành một chìa bị dư.
|
| Bớt một, còn ba chiếc,
| Đủ mở khắp hai bên.
| Ai cũng gật, hơi tiếc,
| Rồi trả tiền, đứng lên.
:::

## Gộp lại thì rộng hơn cả hai

Khoan hãy tin bài thơ, ta phải biết hai nước muốn mua cái gì đã. Oliver tưởng chỉ cần đến được mọi chỗ trong nước này và mọi chỗ trong nước kia là đủ. Nhưng bộ chìa thì không biết dừng ở biên giới. Có một chiếc đưa chốt lên bắc một bước, đến $(0,1,0)$, có một chiếc đưa chốt lên cao một bước, đến $(0,0,1)$, thế nào cũng có người vặn chiếc này rồi vặn tiếp chiếc kia. Chốt đến $(0,1,1)$, mà chỗ ấy không thuộc nước nào.

![Hình 2. Một bước lên bắc trong nước này, một bước lên cao trong nước kia. Chốt đến một chỗ không thuộc nước nào.](figs/02-vi.svg)

Vậy đem hai nước để cạnh nhau thì chưa thành một không gian. Không gian nhỏ nhất chứa cả hai gồm mọi chỗ đến được bằng một vector $\mathbf u$ của $U$ rồi một vector $\mathbf w$ của $W$. Nó gọi là **tổng** $U+W$. Ở đây tổng là tất cả, vì $(x,y,z)=(x,y,0)+(0,0,z)$. Bởi vậy số chìa phải khớp với giá của cả một vũ trụ.

## Lo con đường trước

Bác Edmund gạt hai danh sách sang bên và bắt đầu từ con đường. Riêng con đường thì cần một chiếc, $(1,0,0)$. Một bộ độc lập bao giờ cũng bổ sung được cho thành cơ sở. Bác bổ sung cho nước Bằng chiếc $(0,1,0)$, rồi quay lại con đường, bổ sung cho nước Dốc chiếc $(0,0,1)$. Trên quầy có một chiếc cho con đường, thêm một chiếc cho nước thứ nhất, thêm một chiếc cho nước thứ hai.

Hai không gian nào cũng làm được như thế, và ta có một quy tắc. Các chìa của phần chung có mặt trong số chìa của $U$, lại có mặt trong số chìa của $W$. Cộng hai số lại thì chúng bị đếm hai lần, vậy phải bớt đi một lần:

$$\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$$

Với hai nước láng giềng thì $2+2-1=3$.

Nhưng bộ chìa của bác Edmund có chắc là không thừa chiếc nào không? Biết đâu một chìa của nước thứ hai lại làm được từ các chìa kia, và ba chiếc cũng vẫn là nhiều. Giả sử có một chuyến đi vòng, tức là một tổ hợp của cả bộ đưa chốt về lại hòn đá. Ta chuyển các chìa thêm vào cho nước thứ hai sang một vế. Việc chúng làm chung với nhau thì các chìa của nước thứ nhất cũng làm được. Vậy tổ hợp của chúng nằm trong cả hai nước, và ở đó chỉ dùng chìa của con đường là làm ra nó. Nhưng các chìa của con đường cùng với các chìa thêm vào cho nước thứ hai là một cơ sở của $W$, mà với một cơ sở thì không gì có hai công thức. Vậy các chìa thêm vào ấy không hề được vặn. Còn lại là một chuyến đi vòng với cơ sở của $U$, và ở đó cũng không chiếc nào được vặn. Bộ chìa độc lập.

Sau đó hai chính phủ đặt chìa cho kho bạc. Ổ khóa kho bạc có mười chốt, nên mỗi chiếc chìa là một dãy mười số. Kho bên này cần năm chiếc, kho bên kia cần bốn chiếc, phần mà cả hai bộ cùng mở được cần hai chiếc.

![Hình 3. Năm chiếc và bốn chiếc, trong đó hai chiếc có mặt ở cả hai bên. Cần bảy chiếc.](figs/03-vi.svg)

Lần này bác Edmund viết ngay $5+4-2=7$, và nhìn hai ông đại sứ như thể từ xưa đến nay bác vẫn tính như vậy.

## Hai danh sách không có chìa nào chung

"Thế nhìn danh sách thì làm sao tôi biết được?" bác Edmund hỏi, vì bác không thích bị chính bảng giá của mình sửa lưng. Bác đặt hai danh sách cạnh nhau.

| Nước Bằng | Nước Dốc |
|---|---|
| $\mathbf u_1=(1,1,0)$ | $\mathbf w_1=(1,0,1)$ |
| $\mathbf u_2=(1,-1,0)$ | $\mathbf w_2=(1,0,-1)$ |

Không có chiếc nào nằm trong cả hai danh sách. So hai danh sách với nhau thì chẳng thấy gì để bớt. Nhưng một nước không phải là danh sách chìa của nó. Nước ấy là tất cả những gì bộ chìa làm được. Muốn tìm phần chung, phải hỏi những chỗ nào cả hai bộ cùng đến được:

$$a\mathbf u_1+b\mathbf u_2=c\mathbf w_1+d\mathbf w_2$$

Số thứ hai của các vector cho $a-b=0$, số thứ ba cho $0=c-d$, số thứ nhất cho $a+b=c+d$. Vậy bốn hệ số bằng nhau, và ta được chọn tự do một lần. Chọn hệ số $1$ thì hai vế cùng là $(2,0,0)$, một chỗ trên con đường.

![Hình 4. Chìa của hai danh sách, mỗi chiếc vặn một vòng. Hai danh sách không có chìa nào chung, vậy mà chúng gặp nhau trên đường.](figs/04-vi.svg)

Vậy hoặc là ta tìm một cơ sở của phần chung, hoặc là ta xếp cả bốn chiếc vào một ma trận rồi đếm phần tử trụ. Ở đây có ba phần tử trụ, và chiếc thứ tư làm được từ ba chiếc kia: $\mathbf w_2=\mathbf u_1+\mathbf u_2-\mathbf w_1$.

## Khi nào hai không gian buộc phải gặp nhau

Quy tắc ấy còn đọc ngược lại được. Trong không gian quanh ta, hai mặt phẳng gộp lại không thể có số chiều lớn hơn $3$. Vậy phần chung của chúng có số chiều ít nhất là $2+2-3=1$. Hai mặt phẳng đi qua cùng một điểm thì luôn chung nhau cả một đường thẳng. Bạn cứ lấy hai tấm bìa mà thử, xoay cách nào cũng không làm cho chúng chỉ chung một điểm.

| Hai không gian | $\dim U$, $\dim W$ | Phần chung | Gộp lại |
|---|---|---|---|
| Hai lần cùng một đường thẳng | $1$, $1$ | $1$ | $1$ |
| Hai đường thẳng khác nhau | $1$, $1$ | $0$ | $2$ |
| Một mặt phẳng và một đường thẳng không nằm trong nó | $2$, $1$ | $0$ | $3$ |
| Hai mặt phẳng khác nhau trong không gian | $2$, $2$ | $1$ | $3$ |
| Hai mặt phẳng trong không gian $4$ chiều | $2$, $2$ | ít nhất $0$ | nhiều nhất $4$ |

![Hình 5. Hai đường thẳng, một mặt phẳng và một đường thẳng, hai mặt phẳng. Phần chung tô màu cam.](figs/05-vi.svg)

Ở dòng cuối, quy tắc không bắt buộc điều gì cả. Trong không gian bốn chiều, mặt phẳng gồm mọi $(x,y,0,0)$ và mặt phẳng gồm mọi $(0,0,z,w)$ chỉ có chung vector không. Không ai bày được cảnh ấy lên bàn, nhưng tính toán với nó thì được.

Những không gian lớn thì gặp nhau dù chẳng ai sắp đặt. Có hai đài quan trắc, ngày nào cũng ghi lại thành một dãy mười số. Mọi ngày của đài này đều là tổ hợp của bảy mẫu độc lập, mọi ngày của đài kia là tổ hợp của bảy mẫu độc lập khác. Khi ấy hai không gian chung nhau ít nhất $7+7-10=4$ chiều, và ta biết thế dù chưa nhìn thấy một mẫu nào.

Nếu phần chung chỉ có $\mathbf 0$ thì chẳng phải bớt gì, và tổng ấy gọi là **tổng trực tiếp**, viết là $U\oplus W$. Khi đó mỗi vector của tổng chỉ viết thành $\mathbf u+\mathbf w$ theo một cách. Hai cách khác nhau thì chênh nhau một vector nằm trong cả hai không gian, mà ở đó chỉ có $\mathbf 0$. Các cách gạt của cỗ máy ở trường cũng thế, với phần máy nghe thấy và phần máy không nghe thấy. Hai nước của chúng ta thì khác, vì $(1,1,1)$ là $(1,1,0)+(0,0,1)$ mà cũng là $(0,1,0)+(1,0,1)$. Bước đi dọc con đường thì bước trên đất nước nào cũng được.

## Ông đại sứ thứ ba

Đang đếm dở thì một ông đại sứ thứ ba bước lên thềm, và Oliver lập tức trừ cho cả ba. Với ba chùm chìa thì làm như vậy được: cộng cả ba, bớt phần chung của từng cặp, rồi thêm lại phần chung của cả ba. Với không gian thì sai. Lấy ba con đường qua hòn đá, cùng nằm trong nước Bằng: một đường sang đông, một đường lên bắc, một đường về hướng đông bắc. Hai đường nào cũng chỉ chung nhau hòn đá. Vậy là chẳng có gì để bớt, và đếm ra $1+1+1=3$. Thế nhưng cả ba đường nằm trong một mặt phẳng, hai chiếc chìa là đủ.

![Hình 6. Ba con đường đi qua một điểm. Hai đường nào cũng chỉ chung nhau điểm ấy, mà cả ba cùng nằm trong một mặt phẳng.](figs/06-vi.svg)

Với từng đường trong hai đường kia, đường thứ ba chỉ có chung hòn đá, nhưng nó lại nằm trong tổng của chúng, và so từng cặp thì không thể thấy điều đó. Phải đi từng bước. Trước hết gộp hai đường đầu thành một không gian, sau đó dùng quy tắc cho không gian này và đường thứ ba: $2+1-1=2$.

## Con đường đã đi

![Hình 7. Cách đếm số chìa cho hai không gian.](figs/07-vi.svg)

Hai ông đại sứ trả tiền ba chiếc chìa, riêng con đường thì mỗi ông trả một nửa. Lúc về, hai ông ra cửa lần lượt từng người. Alice đã nghĩ ra cách mời các ông cúi chào ngay trên ngưỡng cửa, mà ai đang cúi chào thì phải đứng lại.

::: {.verse}
**Cách đếm hai nước**

| Đất chung thì đếm đầu tiên,
| Rồi thêm cho đủ hai miền đất riêng.
| Nếu còn nước nữa láng giềng,
| Gộp hai nước trước thành miền mới tinh,
| Rồi thì đếm lại phân minh:
| Đất chung trước đã, kẻo mình đếm hai.
:::

Con đường ra khỏi hai nước thì gặp một cánh cổng, bên cổng có trạm hải quan. Bác Edmund kể rằng ai đi qua cổng cũng bị biến đổi, người cao người thấp, đất bằng đất dốc, tất cả theo cùng một quy tắc. Khi cả một vũ trụ đi qua cánh cổng thì điều gì xảy ra với nó?

## Bí mật toán học

> **Tổng và giao.** Cho $U$ và $W$ là hai không gian con của không gian $V$. Khi đó hai tập sau cũng là không gian con:
>
> $$U+W=\{\mathbf u+\mathbf w:\mathbf u\in U,\ \mathbf w\in W\},\qquad U\cap W=\{\mathbf v:\mathbf v\in U\text{ và }\mathbf v\in W\}$$
>
> **Định lý.** Nếu $U$ và $W$ hữu hạn chiều thì
>
> $$\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$$
>
> **Hệ quả.** Nếu $V$ có số chiều $n$ thì $\dim(U\cap W)\ge\dim U+\dim W-n$.
>
> Nếu $U\cap W=\{\mathbf 0\}$ thì tổng gọi là **tổng trực tiếp**, viết là $U\oplus W$, và mỗi vector trong đó viết được thành $\mathbf u+\mathbf w$ theo đúng một cách.

Ký hiệu $\in$ nghĩa là "nằm trong", còn cặp ngoặc nhọn có dấu hai chấm nghĩa là "tất cả những cái có tính chất ấy". Trong hệ quả có dấu $\ge$ vì $U+W$ có thể nhỏ hơn cả $V$, và khi đó phần chung lớn hơn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giao | Con đường thuộc cả hai nước | Tìm phần chung của hai không gian |
| Tổng | Một bước lên bắc rồi một bước lên cao | Không gian nhỏ nhất chứa cả hai |
| Công thức | Chìa của con đường trước, rồi mới đến phần còn thiếu của từng nước | Đếm mà không đếm trùng |
| So không gian, đừng so danh sách | Hai cặp chìa gặp nhau trên đường | Tìm phần chung mà danh sách không cho thấy |
| Buộc phải gặp nhau | Hai tấm bìa qua cùng một điểm | Biết chắc là có phần chung |
| Ba không gian | Ba con đường trong một mặt phẳng | Nhớ đi từng bước một |

## Thử nghĩ xem

1. Hai không gian $4$ chiều nằm trong một không gian $6$ chiều. Phần chung có số chiều ít nhất là bao nhiêu?
2. Một mặt phẳng sinh bởi $(1,0,0)$ và $(0,1,1)$, một mặt phẳng khác sinh bởi $(1,1,1)$ và $(0,0,1)$. Hãy tìm một vector khác $\mathbf 0$ nằm trong cả hai.
3. Khi nào $U+W$ không lớn hơn $U$? Khi đó công thức nói gì?

::: {.answers}
**Lời giải.** 1. Ít nhất là $4+4-6=2$. 2. Chẳng hạn $(1,1,1)$, tổng của hai chiếc chìa đầu. Hai mặt phẳng khác nhau nên chúng chỉ có chung đường thẳng qua vector này. 3. Khi cả $W$ nằm trong $U$. Lúc ấy $U\cap W=W$, và công thức cho $\dim U+\dim W-\dim W=\dim U$.
:::

## Ghi chú lịch sử

**Một Alice khác.** Alicia Boole sinh năm 1860 ở Cork, bạn bè gọi bà là Alice. Bà không được học hành chính quy. Năm bà khoảng mười tám tuổi, Howard Hinton, người về sau là anh rể bà, mang đến nhà rất nhiều khối gỗ nhỏ hình lập phương, và từ mấy khối gỗ ấy bà bắt đầu nghĩ về không gian bốn chiều. Bà tìm ra rằng trong đó có đúng sáu khối đều. Bà theo dõi hình dạng một khối thay đổi ra sao khi nó đi xuyên qua không gian của chúng ta, rồi làm các lát cắt ấy bằng bìa cứng. Năm 1895, khi đã là bà Stott, bà gửi ảnh chụp các mô hình cho Pieter Schoute, người cũng đang nghiên cứu những lát cắt ấy, và sau đó hai người làm việc cùng nhau gần hai mươi năm. Công thức trong truyện này đã có trong công trình của Hermann Grassmann. Trong không gian bốn chiều của bà Alice, chính nó cho biết vì sao hai mặt phẳng có thể chỉ chung nhau một điểm.

*Nguồn: "Alicia Boole Stott" và "Hermann Grassmann", MacTutor.*
