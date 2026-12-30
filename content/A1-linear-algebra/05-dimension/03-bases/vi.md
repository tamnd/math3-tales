---
title: Không thiếu, không thừa
form: 2
quote: "Hai người đưa tin cùng nói đúng, mà nói khác nhau. Thế thì phải bắt chứ."
by: "Lính canh của phu nhân, trong bản báo cáo"
---

Chiếc hộp nhung đỏ đến bằng đường bưu điện, bên trong trống trơn. Buộc vào hộp là lá thư của một phu nhân ở tận ga cuối, nơi đường tàu dừng lại vì chẳng nghĩ ra còn chỗ nào để đi. Bà muốn đặt một bộ chìa cho rương báu của bà. Rương có nắp phẳng gắn chốt đồng, như mọi chiếc rương tử tế, và bà ra hai điều kiện.

Một là bộ chìa phải đưa được chốt đến mọi chỗ trên nắp. Hai là đến mỗi chỗ chỉ được có một cách. Chữ "một" bà gạch dưới ba lần, đến lần thứ ba thì thủng cả giấy.

Điều kiện đầu thì bác Edmund hiểu. Điều kiện sau thì cả đời làm khóa bác chưa nghe bao giờ, vì có ai lại khó chịu khi được thêm một cách? Bác giao chiếc hộp cho Oliver và Alice. Phải xếp những chìa nào cho một người khách muốn chỗ nào cũng đến được, mà mỗi chỗ chỉ đến bằng một cách?

## Chiếc hộp quá nhẹ

Oliver bắt đầu bằng đúng một chiếc, vì cước bưu điện tính theo cân. Cậu chọn $\mathbf w=(1,1)$, chiếc chìa một vòng vừa đẩy chốt sang đông một ô vừa đẩy lên bắc một ô. Một chiếc làm được hai việc thì chắc là đủ.

Khổ nỗi nó không làm riêng được việc nào. Vặn bao nhiêu vòng thì chốt vẫn chạy trên một đường chéo. Nó đến được $(2,2)$, đến được $(-5,-5)$, còn chỗ $(3,2)$ cách đường ấy có hai đốt ngón tay thì không có công thức nào cả. **Công thức** ở đây là một tổng như $3\mathbf u+2\mathbf v$, trong đó mỗi chìa đi kèm số vòng vặn, tức là **hệ số** của nó.

Vậy là thiếu. Oliver bèn làm ngược lại hẳn. Cậu bỏ vào hộp $\mathbf u=(1,0)$ để sang đông, $\mathbf v=(0,1)$ để lên bắc, rồi bỏ luôn cả $\mathbf w$ cho khỏi ai kêu ca.

## Chiếc hộp quá đầy

Alice đọc lại lá thư và thấy mặt sau kể chuyện bộ chìa lần trước. Hộp lần trước có đúng ba chiếc này. Tối nào phu nhân cũng chọn một chỗ trên nắp, rồi sai hai người đưa tin chạy từ tháp xuống chỗ để rương, mỗi người một cầu thang, phòng khi có người vấp ngã. Một tối, chỗ được chọn là $(3,2)$. Người thứ nhất hô: ba vòng $\mathbf u$, hai vòng $\mathbf v$. Người thứ hai hô: một vòng $\mathbf u$, hai vòng $\mathbf w$.

![Hình 1. Hai công thức cho một chỗ. Đường xanh lam rồi xanh lục gồm ba vòng u và hai vòng v. Đường kia bắt đầu bằng một vòng u rồi đi tiếp hai vòng w màu cam.](figs/01-vi.svg)

Lính canh đoán ngay một trong hai người là kẻ trộm. Họ chỉ không nhất trí được là người nào.

::: {.verse}
**Hai người đưa tin**

| Mỗi người đem một cách,
| Cách nào cũng đến nơi.
| Cãi từ khi thắp nến
| Đến lúc rạng chân trời.
|
| Hộp mở ngay từ tối,
| Có ai ngó đến đâu.
| Anh nào cũng nói đúng
| Mà khổ cả đêm thâu.
|
| Đem cách này mà trừ
| Cách kia, còn lại gì?
| Mấy vòng xoay luẩn quẩn,
| Chốt chẳng buồn bước đi.
:::

Khổ thơ cuối rất đáng làm thử trên giấy. Hai công thức đưa chốt đến cùng một chỗ, vậy hiệu của chúng phải để chốt đứng nguyên ở nhà:

$$(3\mathbf u+2\mathbf v)-(\mathbf u+2\mathbf w)=2\mathbf u+2\mathbf v-2\mathbf w=\mathbf 0$$

Chìa có vặn mà chốt vẫn ở nhà. Có một chuyến đi vòng như vậy nghĩa là ba chiếc chìa **phụ thuộc tuyến tính**. Chiều ngược lại cũng đúng. Đã có một chuyến đi vòng thì ta cộng nó vào công thức nào cũng được, cộng một lần, hai lần hay một trăm lần, chốt vẫn đến đúng chỗ cũ. Vậy với một bộ phụ thuộc, chỗ nào đã đến được thì có vô số công thức. Với một bộ độc lập, không chỗ nào có hơn một công thức.

## Ít nhất một, nhiều nhất một

Bây giờ hai điều kiện của phu nhân đã có tên. "Chỗ nào cũng có công thức" nghĩa là các chìa **sinh ra** cả không gian. "Không chỗ nào có hai công thức" nghĩa là các chìa **độc lập tuyến tính**. Bộ vector có cả hai tính chất ấy gọi là một **cơ sở** của không gian.

| Trong hộp có | Công thức cho chỗ $(3,2)$ | Sinh ra cả nắp? | Độc lập? | Phu nhân sẽ viết |
|---|---|---|---|---|
| $\mathbf w$ | Không có | Không | Có | Thiếu rồi |
| $\mathbf u,\mathbf v,\mathbf w$ | Vô số | Có | Không | Thừa rồi |
| $\mathbf u,2\mathbf u$ | Không có | Không | Không | Vừa thiếu vừa thừa |
| $\mathbf u,\mathbf v$ | Một: $3\mathbf u+2\mathbf v$ | Có | Có | Xin cảm ơn |

Hãy nhìn dòng thứ ba. Hộp ấy có hai chìa, bằng số chìa ở dòng cuối, nhưng cả hai cùng đẩy trên một đường. Với một mặt nắp phẳng thì hai là con số đúng, nhưng hai chiếc còn phải đẩy theo hai đường khác nhau. Hai phép thử hỏi hai chuyện khác nhau, nên hộp có thể thiếu, có thể thừa, có khi vừa thiếu vừa thừa.

Phu nhân cần chuyện đó để làm gì? Có cơ sở, bà chỉ việc gửi đi hai con số thay cho một chỗ trên nắp. Bà biết chắc chỗ nào cũng có hai số của nó, và không ai đọc nhầm hai số ấy sang chỗ khác. Nhờ cơ sở, ta đổi được một chỗ thành một bộ số, rồi từ bộ số tìm lại đúng chỗ ấy.

## Đâu phải chỉ có một hộp đúng

Oliver xếp vào hộp $\mathbf u$ và $\mathbf v$, một chiếc thẳng sang đông, một chiếc thẳng lên bắc, và tin rằng cơ sở của mặt nắp chính là đây, không còn cái nào khác. Bác Edmund lấy trong ngăn kéo ra hai chiếc chìa đẩy xiên rồi hỏi hai chiếc này có dùng được không: $\mathbf p=(1,1)$ và $\mathbf q=(1,-1)$.

Vặn cả hai, mỗi chiếc một vòng, thì chốt đến $(2,0)$. Vậy vặn cả hai, mỗi chiếc nửa vòng, là sang đông một ô. Còn $\mathbf p$ nửa vòng xuôi, $\mathbf q$ nửa vòng ngược là lên bắc một ô. Chúng làm thay được cả $\mathbf u$ lẫn $\mathbf v$, nên chỗ nào trên nắp chúng cũng đến được. Chúng đẩy theo hai đường khác nhau, không chiếc nào ghép được từ chiếc kia, nên chúng cũng độc lập. Với chỗ $(3,2)$, công thức duy nhất là $\tfrac52\mathbf p+\tfrac12\mathbf q$.

![Hình 2. Hai cơ sở của cùng một mặt nắp. Trên mỗi tấm lưới chỉ có một đường đến chỗ đánh dấu: bên trái là ba vòng và hai vòng, bên phải là hai vòng rưỡi và nửa vòng.](figs/02-vi.svg)

Chìa trong một cơ sở không cần phải thẳng theo ô, không cần dài bằng nhau, cũng không cần vuông góc với nhau. Hai chiếc bất kỳ, miễn là không nằm trên một đường thẳng, đều là một cơ sở của mặt nắp phẳng. Vì vậy người ta nói "một cơ sở", chứ không nói như thể chỉ có một. Khi ai đó đưa ta hai con số chỉ một chỗ, ta phải hỏi lại: tính theo cơ sở nào?

## Đi dọc hàng chìa

Bưu điện chưa đến giờ đóng cửa. Trên bàn thợ của bác Edmund còn bừa bộn bốn chiếc chìa cho loại hộp nắp nâng được, số thứ ba của chúng cho biết lên cao mấy bậc. Bác muốn bỏ bớt những chiếc không cần.

Alice đi dọc hàng chìa từ trái sang phải. Đến chiếc nào cô bé cũng hỏi một câu: những chiếc đã giữ có làm thay được chiếc này không? Nếu được, cô đi qua. Nếu không, cô giữ chiếc ấy lại.

![Hình 3. Bốn chiếc chìa trên bàn. Alice giữ a và c. Chìa b bằng hai vòng a, chìa d bằng một vòng a cộng một vòng c.](figs/03-vi.svg)

Vì sao cách ấy đúng? Chiếc nào bị bỏ qua cũng ghép được từ những chiếc đã giữ, nên không mất chỗ nào. Những chiếc được giữ thì độc lập. Giả sử chúng có một chuyến đi vòng, ta hãy nhìn chiếc cuối cùng có vặn trong chuyến ấy. Các chiếc kia làm thay được chiếc ấy, mà chúng đều đứng bên trái và đều đã được giữ. Thế thì lúc đi qua Alice phải bỏ nó lại, vậy mà cô lại giữ. Điều đó vô lý, nên không có chuyến đi vòng nào.

Nếu đi từ phải sang trái, cô sẽ giữ $\mathbf d$ và $\mathbf c$. Đó là một cơ sở khác, tốt không kém.

Hàng chìa dài thì không ai nhìn mà ra công thức. Khi ấy đã có phép khử Gauss. Ta dựng các chìa đứng lên thành các cột của ma trận $A$, tức là một bảng số, rồi khử cho đến dạng bậc thang rút gọn $R$ ở Chương 2. Ở dạng ấy, bậc thang nào cũng mở đầu bằng số $1$, đó là **phần tử trụ**, và mọi số khác trong cột của nó đều bằng $0$. Cột nào có phần tử trụ thì ứng với một chiếc chìa được giữ.

![Hình 4. Bốn chiếc chìa bây giờ đứng thành cột, trước và sau khi khử. Cột thứ nhất và cột thứ ba có phần tử trụ. Chìa được giữ là hai cột ấy của A, ở bên trái.](figs/04-vi.svg)

Hãy nhìn cột thứ hai. Trong $A$ nó gấp đôi cột thứ nhất, vì $\mathbf b=2\mathbf a$. Trong $R$ nó cũng gấp đôi cột thứ nhất. Vì sao vậy? Chuyến đi vòng $2\mathbf a-\mathbf b=\mathbf 0$ là một nghiệm của $A\mathbf x=\mathbf 0$, trong đó bộ số $\mathbf x=(2,-1,0,0)$ ghi số vòng của từng chìa (Chương 3). Phép khử giữ nguyên mọi nghiệm, nên hai bảng có cùng những chuyến đi vòng và cùng những công thức.

Còn bản thân các cột thì có thay đổi, và ở chỗ này Oliver mắc một lỗi nhiều người mắc. Cậu đem hai cột có phần tử trụ của $R$ đi đúc thành chìa: $(1,0,0)$ và $(0,1,0)$. Hai chiếc này chẳng bao giờ nâng chốt lên được, trong khi các chìa trên bàn thì nâng được. Vậy $R$ cho ta biết phải giữ những cột nào, còn cột thì phải lấy từ $A$.

Hộp cũng có khi còn thiếu. Hai chìa $\mathbf a$ và $\mathbf c$ độc lập, nhưng chúng chỉ đến được một mặt phẳng nghiêng trong khoảng không trên nắp. Khi đó ta tìm một chỗ chúng không đến được, chẳng hạn $(0,0,1)$, rồi thêm một chiếc chìa đi thẳng đến đó. Bộ chìa vẫn độc lập, vì chiếc mới không ghép được từ những chiếc cũ. Cứ thế cho đến khi không còn thiếu chỗ nào. Việc này nhất định có lúc xong, vì trong một không gian do ba chìa sinh ra, không thể có quá ba chìa độc lập.

## Chín ngọn đèn

Chiếc hộp đã sẵn sàng lên đường. Nhưng cơ sở không chỉ dùng cho rương với hòm. Trên tường nhà bác Edmund có một tấm biển gồm chín ngọn đèn xếp thành ba hàng, bác dùng nó để viết từng chữ cái cho người qua đường đọc.

![Hình 5. Chữ T là tổng của năm ngọn đèn riêng lẻ. Bốn ngọn còn lại có hệ số 0.](figs/05-vi.svg)

Mỗi hình trên tấm biển là một ma trận chín số, mỗi số cho biết một ngọn đèn sáng đến đâu. Chín hình chỉ có một ngọn đèn sáng làm thành một cơ sở. Chúng sinh ra tất cả, vì hình nào cũng là tổng của các ngọn đèn. Chúng độc lập, vì không ngọn nào thắp lên được bằng những ngọn kia. Một ngọn đèn hỏng cũng như thiếu một chiếc chìa: nếu ngọn ở chính giữa hỏng thì không viết được chữ T nữa. Hai công tắc nối vào cùng một ngọn đèn thì như thừa một chiếc chìa: hai người có thể ghi cùng một chữ theo hai cách khác nhau.

| Không gian | Một cơ sở | Đọc các hệ số ở đâu |
|---|---|---|
| Các hình trên chín ngọn đèn | Chín hình, mỗi hình một ngọn đèn sáng | Độ sáng của từng ngọn |
| Các đa thức $a+bx+cx^2$ | $1,\ x,\ x^2$ | Các số $a$, $b$, $c$ |
| Mặt phẳng nghiêng $x+y+z=0$ | $(-1,1,0)$ và $(-1,0,1)$ | Hai số $y$ và $z$ |

Ở dòng thứ ba, ta được tùy ý chọn $y$ và $z$, còn $x$ thì buộc phải bằng $-y-z$. Mỗi số được tự do chọn cho ta một vector của cơ sở: đặt số ấy bằng $1$, số tự do kia bằng $0$.

## Con đường đã đi

![Hình 6. Bộ còn thiếu thì thêm vào, bộ bị thừa thì bớt đi, và cả hai đường đều dẫn đến một cơ sở.](figs/06-vi.svg)

Oliver đặt hai chiếc $\mathbf u$ và $\mathbf v$ lên lớp nhung đỏ. Trong chiếc hộp rộng thênh, trông chúng hơi lạc lõng. Nhưng phu nhân xin mỗi chỗ một cách, và bây giờ mỗi chỗ có đúng một cách.

::: {.verse}
**Xếp hộp**

| Ít chìa hộp nhẹ, dễ mang,
| Mà bao nhiêu chỗ chốt đang ngóng chờ.
| Thêm chìa lại hóa vẩn vơ:
| Một nơi mấy cách, ai ngờ cãi nhau.
| Hỏi từng chiếc một, trước sau:
| "Những chìa giữ lại ghép mau chiếc này?"
| Ghép xong thì để lại đây,
| Còn không ghép được, giữ ngay bên mình.
| Cuối hàng nhìn hộp mà xinh:
| Nơi nào cũng tới, hành trình một thôi.
:::

Một tuần sau có thư trách móc gửi đến, không phải của phu nhân mà của một ông thợ khóa đối thủ. Ông ta tố bác Edmund lừa khách. Hai chiếc chìa là phung phí, ông viết, thợ giỏi hơn thì chỉ cần một chiếc cũng đủ bộ. Có thể nào hai bộ chìa cùng đầy đủ mà bộ này lại ít chìa hơn bộ kia không?

## Bí mật toán học

> **Định nghĩa.** Các vector $\mathbf v_1,\dots,\mathbf v_n$ là một **cơ sở** của không gian $V$ nếu chúng sinh ra $V$ và độc lập tuyến tính.
>
> **Định lý.** Điều đó xảy ra khi và chỉ khi mỗi $\mathbf v$ trong $V$ viết được thành
>
> $$\mathbf v=c_1\mathbf v_1+\dots+c_n\mathbf v_n$$
>
> với một và chỉ một bộ hệ số $c_1,\dots,c_n$.
>
> **Bớt đi và thêm vào.** Trong một không gian do hữu hạn vector sinh ra, hệ sinh nào cũng chứa một cơ sở, và bộ độc lập nào cũng thêm được vector để thành cơ sở. Với các cột của ma trận $A$, những cột của $A$ nhận được phần tử trụ khi khử là một cơ sở của không gian do tất cả các cột sinh ra.

Các số $c_1,\dots,c_n$ là số vòng của các chìa. Có ít nhất một bộ là nhờ các vector sinh ra $V$. Có nhiều nhất một bộ là nhờ chúng độc lập, vì hai bộ số khác nhau cho cùng một $\mathbf v$ đem trừ đi sẽ cho một chuyến đi vòng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cơ sở | Hộp nhung đỏ có $\mathbf u$ và $\mathbf v$ | Cho mỗi chỗ một bộ số |
| Sinh ra không gian | Không chỗ nào thiếu công thức | Yên tâm là không thiếu |
| Độc lập | Hai công thức trừ nhau, còn lại một chuyến đi vòng | Yên tâm là không ai đọc nhầm sang chỗ khác |
| Nhiều cơ sở | Lưới thẳng và lưới xiên trên cùng một mặt nắp | Chọn cơ sở nào tiện cho việc đang làm |
| Cột có phần tử trụ | Đi dọc bàn thợ từ trái sang phải | Bớt một bộ dài cho thành cơ sở |

## Thử nghĩ xem

1. Bộ $(1,0),(1,1),(1,2)$ có phải là một cơ sở của mặt nắp phẳng không? Nếu không, hãy sửa nó thành một cơ sở.
2. Cho $\mathbf p=(1,1)$ và $\mathbf q=(1,-1)$. Để đến chỗ $(4,0)$ thì mỗi chiếc vặn mấy vòng?
3. Có người thêm vector $\mathbf 0$ vào một cơ sở, vì nghĩ rằng "có hại gì đâu". Các công thức sẽ ra sao?

::: {.answers}
**Lời giải.** 1. Không. Bộ ấy sinh ra cả mặt nắp nhưng phụ thuộc: $(1,0)+(1,2)=2(1,1)$. Bỏ đi một chiếc bất kỳ, hai chiếc còn lại là một cơ sở. 2. Mỗi chiếc hai vòng: $2\mathbf p+2\mathbf q=(4,0)$. 3. Mỗi chỗ có vô số công thức, vì $\mathbf 0$ mang hệ số nào cũng được. Bộ ấy vẫn sinh ra cả không gian, nhưng đã phụ thuộc nên không còn là cơ sở.
:::

## Ghi chú lịch sử

**Một cơ sở chưa ai nhìn thấy.** Năm 1905 Georg Hamel công bố một cơ sở cho các số thực, tức là tất cả các số trên cây thước. Hệ số phải là phân số, và mỗi số có đúng một công thức gồm hữu hạn chìa. Không thể tìm cơ sở ấy bằng cách đi dọc bàn thợ, vì hàng chìa dài đến mức không ai đi hết được. Hamel dùng tiên đề chọn, một quy tắc bảo đảm rằng có một bộ như vậy nhưng không chỉ nó ra. Hai điều kiện vẫn là hai điều kiện của phu nhân có chiếc hộp nhung đỏ: số nào cũng phải có công thức, và không số nào được có hai.

*Nguồn: "Georg Karl Wilhelm Hamel", MacTutor.*

**Tên gọi.** Từ "basis", nghĩa là cơ sở, được tìm thấy năm 1879 trong một bài báo của Georg Frobenius và Ludwig Stickelberger. Bài ấy viết về nhóm, cũng là những thế giới được dựng lên từ một ít phần tử.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục B, MacTutor.*
