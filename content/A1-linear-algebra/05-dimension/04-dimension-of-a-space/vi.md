---
title: Bảng giá của các vũ trụ
form: 2
quote: "Nhà tôi có mỗi cây chổi. Lấy đâu ra mà dùng hết ba chiều?"
by: "Ông chủ tủ chổi, lúc nhận hóa đơn"
---

"Bán vũ trụ, tính tiền theo chìa." Bảng giá treo ở cửa hàng bác Edmund mở đầu như thế, bên dưới có ba dòng. Một đường tàu dài vô tận: một chìa. Một mặt bàn con: hai chìa. Một cái tủ đựng chổi: ba chìa.

Công ty đường sắt đã trả tiền, và mừng thầm. Ông chủ tủ chổi thì chưa trả. Sáng nào ông cũng đến để nói rằng cái tủ của ông bước một bước là hết, còn đường tàu kia đi đến tận chân trời, thế mà nó lại rẻ hơn là làm sao?

Rồi một hôm thứ ba, ông thợ khóa đối thủ cũng tới, đầu đội mũ cao, tay xách hòm nhỏ. Ông cũng chê bảng giá, nhưng chê kiểu khác. Theo ông, một vũ trụ cần mấy chìa là do tay nghề. Thợ vụng thì cần hai chiếc cho một mặt bàn, còn ông chỉ cần một. Nếu ông sai, bác Edmund cứ lấy cái mũ. Vậy số chìa là chuyện của vũ trụ, hay là chuyện của người thợ?

## Một chiếc chìa rất giỏi

Bộ chìa đầy đủ, không để sót chỗ nào mà mỗi chỗ chỉ có một công thức, gọi là một **cơ sở**. Cơ sở của bác Edmund cho mặt bàn là $\mathbf e_1=(1,0)$ và $\mathbf e_2=(0,1)$, một chiếc sang đông, một chiếc lên bắc.

Ông thợ kia mở hòm. Trên lớp lụa xanh là một chiếc chìa có răng ở cả hai bên, vặn một vòng thì chốt chạy một mạch sang đông $17$ ô và xuống nam $4$ ô. Ông vặn xuôi, ông vặn ngược, rồi ông nín thở vặn từng tí một. Cái chốt cứ chạy lên chạy xuống trên một đường thẳng. Đường ấy dài thật, nhưng vụn bánh rải khắp phần còn lại của mặt bàn thì cái chốt không chạm được đến mẩu nào.

Tay nghề ông không tồi, và hôm sau ông quay lại với chiếc chìa thứ hai. Lần này chốt đi được khắp bàn, có điều như thế là hai chiếc, bằng số chìa của bác Edmund. Hôm sau nữa, đang đà vui tay, ông thêm chiếc thứ ba, và thế là có những chỗ có đến hai công thức.

::: {.verse}
**Cái mũ của ông thợ**

| Ông rằng: "Một chiếc là xong,
| Nếu thua, mũ để treo trong tiệm này."
| Xoay xuôi, xoay ngược, xoay xoay,
| Chốt đi một vệt, mặt mày ông xanh.
|
| Bác rằng: "Đổi chỗ cho nhanh:
| Số ông nhiều nhất cũng thành số tôi.
| Đổi vai, lập luận thế thôi:
| Số tôi nhiều nhất cũng rồi bằng ông.
| Bằng nhau đấy nhé, phải không?
| Thôi thì chiếc mũ, xin ông treo vào."
:::

## Vì sao mất mũ

Nửa sau bài thơ là một chứng minh rút gọn, bây giờ ta đi lại cho chậm. Giả sử ông thợ kia có một cơ sở nào đó của mặt bàn gồm $m$ chìa, còn bác Edmund có một cơ sở gồm $n$ chìa. Ta đã biết cái lệ của tấm bảng có móc: các chìa độc lập lần lượt thế chỗ các chìa của một hệ sinh, một đổi một, nên số chìa độc lập không bao giờ nhiều hơn số chìa của hệ sinh.

Bây giờ dùng cái lệ ấy hai lần. Chìa của ông thợ độc lập, chìa của bác Edmund sinh ra cả mặt bàn, vậy $m\le n$. Nhưng chìa của bác Edmund cũng độc lập, và chìa của ông thợ cũng sinh ra cả mặt bàn, vậy $n\le m$. Hai số mà không số nào lớn hơn số nào thì bằng nhau.

![Hình 1. Cùng một cái lệ, dùng theo cả hai chiều. Chìa của ông thợ thế chỗ chìa của bác Edmund nên m ≤ n. Rồi chìa của bác Edmund thế chỗ chìa của ông thợ nên n ≤ m.](figs/01-vi.svg)

Vậy mọi cơ sở của cùng một không gian đều có số vector như nhau, dù ai làm ra chúng, dù chúng dài ngắn, thẳng xiên hay đắt rẻ. Con số ấy gọi là **số chiều** của không gian, viết là $\dim$. Mặt bàn có $\dim=2$.

## Không phải to hay nhỏ

Đường tàu có số chiều $1$, mặt bàn $2$, tủ chổi $3$. Số chiều không cho biết một vật to đến đâu. Nó đếm xem phải cho biết mấy số thì mới nói được mình đang ở chỗ nào.

![Hình 2. Trên đường tàu, một số đủ cho biết cái chốt ở đâu. Trên mặt bàn cần hai số, trong tủ cần ba số.](figs/02-vi.svg)

Trên đường tàu chỉ cần một số: cách ga bao xa. Trong tủ chổi thì phải nói vào sâu bao nhiêu, lệch sang bên bao nhiêu và cao bao nhiêu, dù mỗi thứ chỉ có một gang tay. (Với nhà toán học, đường tàu, mặt bàn và cái tủ đều kéo dài mãi theo các hướng của chúng, vì phải vặn được bao nhiêu vòng tùy thích mà chốt không rơi ra ngoài. Ông chủ tủ chổi được báo rằng phần kéo dài ấy đã tính trong giá.)

Cũng đừng đếm những con số được viết ra. Mái cửa hàng bác Edmund là một mặt phẳng nghiêng. Con mèo nằm trên mái có ba số: sang đông bao nhiêu, lên bắc bao nhiêu, cao bao nhiêu. Nhưng con mèo chỉ được tự do chọn hai số. Phía trên mỗi điểm của nền nhà, mái chỉ có một độ cao, là $z=\tfrac12x+\tfrac12y$, nên số thứ ba tính được từ hai số kia.

![Hình 3. Mái nghiêng. Hai mũi tên là đủ: p sang đông hai ô và lên cao một bậc, q lên bắc hai ô và cũng lên cao một bậc. Phía trên điểm (3, 1), mái cao 2 bậc, không thể khác.](figs/03-vi.svg)

Hai mũi tên $\mathbf p=(2,0,1)$ và $\mathbf q=(0,2,1)$ đến được mọi điểm trên mái, nên mái có số chiều $2$. Nhà của cái chốt ở đây là một điểm của mái, điểm $(0,0,0)$. Mái nào không đi qua điểm ấy thì không phải là một không gian theo nghĩa của ta, vì cái chốt lúc nào cũng phải được phép ở nhà.

## Ba tay quay và một đường cong

Trong tủ kính có một cái máy vẽ đường cong lên giấy. Máy có ba tay quay, ứng với ba số $a$, $b$, $c$, và nó vẽ đường $y=a+bx+cx^2$. Tờ giấy thì phẳng, nên Oliver dán ngay lên máy cái nhãn "số chiều 2".

![Hình 4. Một cái máy có ba tay quay. Tay thứ nhất đưa đường cong lên xuống. Tay thứ hai đổi độ dốc ở chỗ đường cong cắt trục y, như các vạch đen ngắn cho thấy. Tay thứ ba làm nó cong thêm. Đường màu xanh ở cả ba hình là cùng một đường.](figs/04-vi.svg)

Cậu đếm nhầm rồi. Ta không hỏi đường cong nằm ở đâu, ta hỏi khi chọn một đường cong thì có mấy số được tự do chọn. Mỗi tay quay cho một số. Đa thức nào thuộc loại ấy cũng là một tổ hợp của $1$, $x$ và $x^2$, và không gian gồm tất cả các đa thức ấy, ký hiệu $\mathcal P_2$, có số chiều $3$.

Thêm một điều kiện thì có thể mất một số được tự do chọn. Nếu mọi đường cong đều phải đi qua điểm $(1,0)$ thì $a+b+c=0$. Ta chọn $b$ và $c$, còn $a=-b-c$ theo đó mà ra. Mỗi số được tự do chọn cho ta một chiếc chìa: đặt số ấy bằng $1$, các số tự do kia bằng $0$. Với $b=1$, $c=0$ ta được $x-1$, với $b=0$, $c=1$ ta được $x^2-1$. Đường cong nào thuộc loại này cũng là $b(x-1)+c(x^2-1)$, nên các số ta chọn chính là hệ số của hai chiếc chìa, và số chiều là $2$.

| Không gian | Các số được tự do chọn | $\dim$ |
|---|---|---:|
| $\mathcal P_{10}$, các đa thức bậc không quá $10$ | Các số đứng trước $1,x,\dots,x^{10}$ | $11$ |
| Ma trận $10$ hàng, $10$ cột | Từng ô một | $100$ |
| Ma trận đối xứng $3$ hàng, $3$ cột | Đường chéo chính và ba ô phía trên | $6$ |
| Ảnh màu có $1920\times1080$ điểm | Đỏ, lục, lam của từng điểm, số nào cũng được | $6\,220\,800$ |
| Chỉ có vector $\mathbf 0$ | Không có số nào | $0$ |

Với ma trận đối xứng, hai nửa ở hai bên đường chéo chính (kẻ từ góc trên bên trái xuống góc dưới bên phải) soi gương vào nhau, nên biết nửa trên thì suy ra nửa dưới. Với ảnh màu, ta phải cho phép mọi con số, kể cả số âm, nếu không thì cộng ảnh với ảnh có khi ra ngoài không gian. Ở dòng cuối, cơ sở là bộ rỗng, một chiếc hộp không có chìa nào. Cái chốt chỉ việc ở nhà, mà ở nhà thì chẳng cần chìa. Bỏ chìa $\mathbf 0$ vào cũng không được, vì bộ nào có $\mathbf 0$ thì không bao giờ độc lập.

## Vũ trụ nằm trong vũ trụ

Mặt bàn kê được vào trong tủ, đường tàu vẽ được lên mặt bàn. Một không gian nằm trong một không gian khác thì có số chiều lớn nhất là bao nhiêu?

Một cơ sở của không gian nằm trong là một bộ độc lập của không gian bên ngoài, nên nó không thể nhiều chìa hơn. Trong không gian ba chiều quen thuộc có: riêng vector $\mathbf 0$, các đường thẳng đi qua nhà, các mặt phẳng đi qua nhà, và toàn bộ không gian. Giữa chúng không còn gì khác. Chẳng có vũ trụ nào hai chiều rưỡi.

![Hình 5. Mọi kiểu không gian nằm trong không gian ba chiều. Kiểu nào cũng đi qua nhà của cái chốt.](figs/05-vi.svg)

Nếu không gian nằm trong cũng có số chiều $3$ thì nó chính là cả không gian. Giả sử còn sót một chỗ bên ngoài. Ta thêm vào ba chìa cũ một chìa đi đến chỗ ấy, và được bốn chìa độc lập, trong một không gian do ba chìa sinh ra. Điều đó không thể có.

Cũng nhờ ý ấy, khi thử xem một bộ có phải cơ sở không, ta bớt được một nửa công việc. Nếu đã biết số chiều là $n$, và trong tay có đúng $n$ vector, thì chỉ cần làm một trong hai phép thử.

| Đã biết về $n$ vector | Vì sao chúng là cơ sở của không gian $n$ chiều |
|---|---|
| Chúng độc lập | Nếu chúng còn sót một chỗ thì thêm được một vector nữa. Khi đó có $n+1$ vector độc lập, nhiều quá số chiều, vô lý. |
| Chúng sinh ra không gian | Nếu chúng phụ thuộc thì bỏ được một vector. Khi đó $n-1$ vector đã sinh ra không gian, ít quá số chiều, vô lý. |

Ví dụ, $1$, $x-1$ và $(x-1)^2$ độc lập, vì đa thức nào cũng có một lũy thừa của $x$ mà các đa thức đứng trước không có, nên không ghép được từ chúng. Trong $\mathcal P_2$ ta có đúng ba đa thức như thế. Vậy chúng là một cơ sở, khỏi phải chứng minh rằng chúng ghép được mọi đa thức.

Muốn dùng cách này thì số vector phải đúng đã. Một chiếc chìa đứng riêng cũng độc lập, nhưng nó không phải là cơ sở của mặt bàn.

## Vũ trụ không có giá

Rồi có người hỏi mua không gian gồm tất cả các đa thức, lũy thừa cao bao nhiêu cũng được. Bác Edmund lấy giấy ra ghi tên từng chìa: $1$, $x$, $x^2$. Ăn tối xong bác ghi đến $x^{40}$. Nhưng danh sách dài đến đâu thì trong đó cũng có một lũy thừa cao nhất, gọi là $x^N$, và $x^{N+1}$ không ghép được từ danh sách ấy. Vậy không có bộ hữu hạn nào sinh ra không gian này. Ta nói không gian này **vô hạn chiều**. Từ hôm ấy, dưới dòng tủ chổi có thêm dòng thứ tư: "Xin mai quay lại hỏi".

## Con đường đã đi

![Hình 6. Một con số và bốn cách dùng nó.](figs/06-vi.svg)

Chiếc mũ của ông thợ bây giờ treo cạnh tấm bảng có móc. Số chìa là của vũ trụ, còn tay nghề của người thợ chỉ quyết định được đó là những chiếc chìa nào.

::: {.verse}
**Bảng giá**

| Đường tàu dài hút mắt
| Chỉ tính một chìa thôi.
| Mặt bàn con con ấy
| Thì hai chìa, xin mời!
|
| Cái tủ đựng chổi cũ
| Ba chìa mới đủ dùng,
| Dù bên trong chật ních
| Cây chổi với cái thùng.
|
| Ai chỉ có một điểm
| Xin cất ví vào ngay.
| Chốt ở nhà sẵn đấy,
| Vặn chi cho mỏi tay.
:::

Ông chủ tủ chổi cuối cùng cũng trả tiền, và nhờ gửi ba chiếc chìa đến tận nhà. Oliver ghi địa chỉ lên gói. Đó là hai con số, vì thị trấn cũng như mặt bàn, có số chiều $2$. Alice nhìn qua vai cậu rồi bảo hai số ấy sai. Oliver bảo đúng. Nếu mỗi chỗ trong thị trấn cần hai con số, thì đó là hai con số nào?

## Bí mật toán học

> **Định lý.** Nếu không gian $V$ do hữu hạn vector sinh ra thì mọi cơ sở của $V$ có số vector như nhau. Số ấy là **số chiều** $\dim V$. Không gian $\{\mathbf 0\}$ có số chiều $0$.
>
> **Không gian con.** Nếu $U$ là không gian con của $V$ và $\dim V$ hữu hạn thì $\dim U\le\dim V$. Nếu $\dim U=\dim V$ thì $U=V$.
>
> **Đường tắt.** Nếu $\dim V=n$ thì $n$ vector độc lập trong $V$ là một cơ sở, và $n$ vector sinh ra $V$ cũng là một cơ sở.

Không gian con là một không gian nằm trong không gian khác: nó chứa $\mathbf 0$, và cộng hay nhân các vector của nó với một số thì vẫn ở trong nó. Ký hiệu $\{\mathbf 0\}$ chỉ không gian có duy nhất một vector là vector $\mathbf 0$. Nếu chẳng bộ hữu hạn nào sinh ra $V$, ta nói $V$ vô hạn chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số chiều | Số chìa trong một bộ đầy đủ, bộ nào cũng thế | Gắn cho mỗi không gian một con số, khỏi mặc cả |
| Luôn là một số | Hai hộp chìa thế chỗ lẫn nhau | So sánh hai cơ sở mà không cần nhìn chìa |
| Số được tự do chọn | Con mèo trên mái có ba số mà chỉ được chọn hai | Tìm số chiều cho nhanh |
| Không gian con | Điểm, đường, mặt, cả không gian | Biết những số chiều nào có thể có |
| Đường tắt | $n$ chìa trên $n$ móc | Làm một phép thử thay cho hai |

## Thử nghĩ xem

1. Không gian gồm mọi bộ $(x,y,z,w)$ có $x=y$ và $z=w$ có số chiều bao nhiêu?
2. Có thể có năm đa thức độc lập trong $\mathcal P_3$ không?
3. Trong không gian có hai mặt phẳng cùng đi qua nhà của cái chốt, mặt này chứa mặt kia. Ta biết gì về chúng?

::: {.answers}
**Lời giải.** 1. Số chiều là $2$. Ta chọn $x$ và $z$, hai số kia theo đó mà ra. Một cơ sở là $(1,1,0,0)$ và $(0,0,1,1)$. 2. Không. Không gian $\mathcal P_3$ có cơ sở $1,x,x^2,x^3$, nên số chiều là $4$, và nhiều hơn bốn vector thì phụ thuộc. 3. Chúng là một. Cả hai có số chiều $2$, mà không gian con có đủ số chiều thì chính là cả không gian.
:::

## Ghi chú lịch sử

**Thấy rồi mà vẫn chưa tin.** Ta dễ nghĩ rằng mặt phẳng có số chiều lớn hơn đường thẳng vì nó nhiều điểm hơn. Năm 1877, Georg Cantor viết thư cho bạn là Richard Dedekind, chứng minh rằng không phải thế. Có thể ghép từng điểm của một đoạn thẳng ngắn với từng điểm của một hình vuông, một hình lập phương, hay một hình nhiều chiều hơn nữa, mà không điểm nào bị thừa ra. "Tôi thấy rồi, nhưng tôi không tin!" ông viết. Số chiều thì đếm chìa, mà muốn có chìa thì phải có phép cộng và phép nhân với một số, những thứ mà một đống điểm không có.

*Nguồn: "Georg Ferdinand Ludwig Philipp Cantor", MacTutor.*

**Nhiều nhất là bao nhiêu vector độc lập.** Năm 1888, trong một cuốn sách viết về lý thuyết của Grassmann, Giuseppe Peano ghi ra các quy tắc của một không gian tuyến tính. Ông định nghĩa số chiều là số lớn nhất các phần tử độc lập của không gian ấy. Ông cũng viết rằng các đa thức bậc không quá $n$ làm thành một không gian $n+1$ chiều, còn nếu không giới hạn lũy thừa thì số chiều là vô hạn.

*Nguồn: "Abstract linear spaces", MacTutor.*
