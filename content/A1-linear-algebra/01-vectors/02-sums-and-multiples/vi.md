---
title: Hai người khổng lồ kéo dây
form: 2
quote: "Tôi đã ngủ qua bao nhiêu trận kéo trên bức tượng này. Kéo càng khỏe, tôi ngủ càng ngon."
by: "Con bồ câu trên mũ bức tượng"
---

Tiếng quát tháo ngoài quảng trường là của Boris và Magnus, hai người khỏe nhất làng, được cả làng gọi là hai người khổng lồ. Boris tóc đen, mặc áo xanh. Magnus tóc vàng, mặc áo cam, có bộ ria mép mà trước mỗi việc hệ trọng anh đều chải lại. Hai người đã nhận lời dời bức tượng ở giữa quảng trường sang một chỗ khô ráo hơn. Đó là tượng một nhân vật nổi tiếng, nhưng mưa đã rửa trôi mất cái tên, nên bây giờ không ai biết ông ấy nổi tiếng đến mức nào.

Mỗi người buộc một sợi dây vào tượng và kéo với lực 1000 niutơn. Niutơn là đơn vị đo lực đẩy và lực kéo. Muốn giữ một vật nặng khoảng 100 kilôgam lơ lửng trên không thì cần 1000 niutơn. Tấm biển dưới bệ ghi rằng phải kéo mạnh hơn 1700 niutơn thì tượng mới trượt. Oliver đọc biển, lấy 1000 cộng 1000, rồi bảo mọi người đứng lùi ra.

Nhưng bức tượng không trượt. Boris kéo sang phía đông, vì xưa nay anh vẫn kéo như thế. Magnus kéo sang phía tây, vì anh không muốn đứng sau lưng Boris. Họ kéo như vậy từ bữa sáng, còn trên mũ bức tượng, một con bồ câu đang ngủ.

![Hình 1. Hai lực kéo rất mạnh, theo hai hướng ngược nhau.](figs/01-vi.svg)

::: {.verse}
**Con bồ câu trên mũ**

| Boris cầm dây kéo,
| Mặt đỏ tựa than hồng.
| Magnus kéo ngược lại,
| Tượng có nhích gì không?
|
| Kéo qua bữa ăn sáng,
| Kéo lấn bữa ăn trưa.
| Bồ câu trên mũ tượng
| Ngáp dài: "Xong hay chưa?"
|
| "Tôi khỏe bằng anh đấy!"
| "Thì anh khỏe bằng tôi!"
| Ngang sức mà ngược hướng
| Nên tượng đứng yên thôi.
|
| Có bạn sang kéo giúp,
| Đừng vội nói cảm ơn.
| Hỏi bạn kéo phía nào,
| Kẻo hai mà chẳng hơn.
:::

"Hai chú ấy có lười đâu," Oliver nói, "vậy bao nhiêu sức biến đi đâu hết?"

## Đông cộng với đông

Lực kéo vừa có độ lớn vừa có hướng. Vậy lực kéo là một vector: một mũi tên, và cũng viết được thành một bộ số. Như hôm ở bờ sông, thành phần thứ nhất cho biết kéo sang đông bao nhiêu, thành phần thứ hai cho biết kéo lên bắc bao nhiêu. Boris kéo $(1000;0)$. Magnus kéo $(-1000;0)$, vì tây ngược với đông.

Muốn **cộng** hai vector, ta cộng hai thành phần thứ nhất với nhau, rồi cộng hai thành phần thứ hai với nhau. Làm như vậy vì phần kéo sang đông của sợi dây này chỉ góp được với phần kéo sang đông của sợi dây kia. Kéo sang đông thì không bao giờ biến thành kéo lên bắc. Với hai người khổng lồ, ta có:

$$(1000;0)+(-1000;0)=(0;0)$$

Đây là **vector** $\mathbf 0$, một mũi tên có độ dài bằng 0. Khi nói, ta đọc là "vector-không". Chữ $\mathbf 0$ in đậm, để khỏi lẫn với con số 0. Không có chút sức nào biến mất. Hai sợi dây vẫn căng như cũ, nhưng tổng của hai lực là $\mathbf 0$, mà bức tượng thì chỉ nghe theo tổng.

Lấy những con số nhỏ hơn thì dễ thấy hơn. Cô bé Alice chọn $\mathbf a=(3;1)$ và $\mathbf b=(1;2)$:

$$\mathbf a+\mathbf b=(3+1;\ 1+2)=(4;\ 3)$$

Cô vẽ $\mathbf a$ trước, rồi vẽ $\mathbf b$ bắt đầu từ ngọn của $\mathbf a$. Mũi tên muốn bắt đầu từ đâu cũng được, nên làm thế không sai. Đi hết hai mũi tên thì đến $(4;3)$. Sau đó cô làm ngược lại, vẽ $\mathbf b$ trước rồi mới đến $\mathbf a$. Cô vẫn đến đúng chỗ ấy, vì $3+1$ và $1+3$ là cùng một số.

![Hình 2. Hai lối đi, một nơi đến. Tổng đi thẳng một mạch đến đó.](figs/02-vi.svg)

Hai lối đi ấy vây thành một hình có bốn cạnh, các cạnh đối diện song song với nhau. Đó là **hình bình hành**. Đoạn thẳng nối hai góc đối diện gọi là **đường chéo**, và tổng là đường chéo xuất phát từ gốc chung của hai mũi tên. Sách giáo khoa gọi đây là **quy tắc hình bình hành**. Con thuyền hôm qua đã đi đúng như thế. Dòng sông cho $(1;0)$, mái chèo cho $(0;2)$, và thuyền đi theo đường chéo $(1;2)$.

## 1000 với 1000 là bao nhiêu?

Giáo sư Abel bảo hai người khổng lồ làm lại từ đầu, lần này cả hai cùng kéo sang phía đông. Bức tượng trượt đi ngay. Con bồ câu mở một mắt rồi nhắm lại. Sau đó Boris đứng nguyên chỗ cũ, còn Magnus cầm dây đi vòng dần lên phía bắc. Alice ghi lại xem hai mũi tên cộng lại được gì.

| Góc giữa hai sợi dây | Boris | Magnus | Tổng | Độ dài của tổng | Tượng có trượt không? |
|---:|---|---|---|---:|---|
| 0° | $(1000;0)$ | $(1000;0)$ | $(2000;0)$ | 2000 | có |
| 60° | $(1000;0)$ | $(500;866)$ | $(1500;866)$ | 1732 | có |
| 90° | $(1000;0)$ | $(0;1000)$ | $(1000;1000)$ | 1414 | không |
| 120° | $(1000;0)$ | $(-500;866)$ | $(500;866)$ | 1000 | không |
| 180° | $(1000;0)$ | $(-1000;0)$ | $(0;0)$ | 0 | không |

Hai số 500 và 866 có thể đo trên một hình vẽ mà mỗi xentimét ứng với 100 niutơn. Ở góc 60°, ngọn mũi tên của Magnus nằm lệch sang phải 5 xentimét và cao khoảng 8,66 xentimét. Mũi tên ấy là một cạnh của tam giác đều có cạnh 1000, mà đường cao của tam giác đều thì rơi đúng giữa đáy. Vậy sang phải là 500, lên cao là $\sqrt{1000^2-500^2}\approx866$.

Độ dài vẫn tính theo định lý Pythagoras. Chẳng hạn khi hai dây vuông góc, độ dài là $\sqrt{1000^2+1000^2}\approx1414$.

![Hình 3. Vẫn hai lực ấy, đặt ở năm góc khác nhau. Mũi tên dày là tổng.](figs/03-vi.svg)

Vậy con số 2000 của Oliver chỉ đúng trong một trường hợp, là khi hai sợi dây cùng hướng. Trong mọi trường hợp khác, độ dài của tổng nhỏ hơn tổng hai độ dài. Hình 2 cho thấy vì sao. Đi hết $\mathbf a$ rồi đi tiếp $\mathbf b$ là đi một đường gấp khúc. Tổng thì đi thẳng đến cùng nơi ấy, mà đường thẳng bao giờ cũng ngắn hơn đường gấp khúc. Ở góc 120°, ba mũi tên dài bằng nhau, và hai người khổng lồ kéo chỉ bằng đúng một người. Magnus nghĩ về chuyện này khá lâu. Rồi anh xin phép về nhà.

## Một mũi tên, lấy mấy lần

Nếu cả hai lực kéo đều là mũi tên $\mathbf a=(3;1)$ thì tổng là $(3+3;\ 1+1)=(6;2)$. Ta viết tổng này là $2\mathbf a$. Nói chung, muốn **nhân** một vector với một số, ta nhân từng thành phần với số đó. Mũi tên mới vẫn nằm trên đường thẳng cũ. Có khi mũi tên dài ra, có khi ngắn lại, có khi quay về hướng ngược lại:

$$2\mathbf a=(6;2),\qquad \tfrac12\mathbf a=(1{,}5;\ 0{,}5),\qquad -\mathbf a=(-3;-1)$$

![Hình 4. Các bội của một mũi tên đều nằm trên đường đứt nét. Vài mũi tên được vẽ lệch ra một chút cho dễ nhìn. Dấu trừ quay mũi tên về hướng ngược lại.](figs/04-vi.svg)

Con số đứng trước gọi là **vô hướng**, vì bản thân con số chẳng có hướng, chỉ kéo giãn hay thu ngắn mũi tên. Nhân với $2$ thì mũi tên dài gấp đôi. Nhân với $\tfrac12$ thì còn một nửa. Nhân với một số âm thì mũi tên còn quay ngược hướng, riêng với $-1$ thì mũi tên chỉ quay chứ không đổi độ dài. Nhân với $0$ thì chỉ còn $\mathbf 0$. Đó là vector duy nhất có độ dài bằng 0, và cũng là vector duy nhất không có hướng xác định.

Giáo sư Abel quen vector $\mathbf 0$ từ lâu. Chủ nhật nào ông cũng đi bộ mười kilômét quanh làng rồi về đúng cửa nhà mình. Cộng tất cả các bước dời trong chuyến đi ấy lại thì được $\mathbf 0$. Hai bàn chân ông không đồng ý, vì tổng các bước dời chỉ cho biết chuyến đi kết thúc ở đâu, chứ không cho biết ông đã đi bao xa.

## Sợi dây còn thiếu

Bức tượng vẫn chưa đến nơi. Góc khô ráo của quảng trường nằm chếch lên phía bắc, và Alice đã đo hướng đến đó. Cô bảo tổng hai lực phải là $\mathbf w=(5;3)$, trong đó 1 ứng với 300 niutơn. Boris đã cởi áo khoác và đang kéo $\mathbf a=(3;1)$. Vậy phần Magnus là bao nhiêu?

Ta cần mũi tên đưa ta từ $\mathbf a$ đến $\mathbf w$. Đó là **hiệu** $\mathbf w-\mathbf a$, và ta tính theo từng thành phần:

$$\mathbf w-\mathbf a=(5-3;\ 3-1)=(2;\ 2)$$

![Hình 5. Hiệu là mũi tên còn thiếu, bắt đầu ở ngọn của a và kết thúc ở ngọn của w.](figs/05-vi.svg)

Đây lại là phép lấy ngọn trừ gốc. Thử lại bằng phép cộng: $(3;1)+(2;2)=(5;3)$. Vậy khi đã biết đích và sợi dây thứ nhất, ta không phải đoán sợi dây thứ hai. Kéo thế đã đủ mạnh chưa? Tổng có độ dài $\sqrt{5^2+3^2}\approx5{,}83$, tức là khoảng 1749 niutơn, lớn hơn con số 1700 trên tấm biển. Để được như vậy, Boris cần $\sqrt{10}$ lần 300, tức khoảng 949 niutơn, còn Magnus cần $\sqrt8$ lần 300, tức khoảng 849 niutơn. Không ai phải kéo mạnh hơn lúc trước. Bức tượng trượt về chỗ mới, và lần này con bồ câu mở cả hai mắt, phàn nàn ầm ĩ.

## Những quy tắc không ai phải học lại

Oliver lo rằng có mũi tên thì lại phải học một loạt quy tắc mới. Hóa ra toàn quy tắc cũ:

| Quy tắc | Nói bằng lời |
|---|---|
| $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ | Cộng mũi tên nào trước cũng được |
| $(\mathbf u+\mathbf v)+\mathbf w=\mathbf u+(\mathbf v+\mathbf w)$ | Có ba mũi tên thì gộp hai mũi tên nào trước cũng được |
| $\mathbf u+\mathbf 0=\mathbf u$ và $\mathbf u+(-\mathbf u)=\mathbf 0$ | Cộng thêm $\mathbf 0$ thì mũi tên vẫn như cũ, đi rồi quay lại thì được $\mathbf 0$ |
| $c(\mathbf u+\mathbf v)=c\mathbf u+c\mathbf v$ | Kéo giãn tổng, hay kéo giãn từng phần rồi cộng, đều như nhau |
| $(c+d)\mathbf u=c\mathbf u+d\mathbf u$ | Hai lần rồi thêm ba lần là năm lần |
| $c(d\mathbf u)=(cd)\mathbf u$ và $1\mathbf u=\mathbf u$ | Gấp ba rồi gấp đôi là gấp sáu |

Thử hàng thứ tư với $c=2$ và hai mũi tên $(3;1)$, $(1;2)$. Kéo giãn tổng thì được $2\,(4;3)=(8;6)$, còn kéo giãn từng phần rồi cộng thì được $(6;2)+(2;4)=(8;6)$, vẫn thế. Hàng nào cũng đúng vì cùng một lý do. Mỗi thành phần là một con số, mà các con số thì đã theo những quy tắc này từ ngày ta mới học tính. Nếu chỉ nhìn thành phần thứ nhất thì mỗi hàng trong bảng là một quy tắc của phép tính với số. Với thành phần thứ hai cũng vậy.

Có hai điều không nằm trong bảng. Ta không cộng được một bộ hai số với một bộ ba số, chẳng hạn $(1;2)$ với $(1;2;2)$, vì số cuối lẻ ra, chẳng có bạn mà cộng. Bảng cũng không có quy tắc nào nhân mũi tên này với mũi tên kia. Đến truyện 1.4 ta sẽ gặp một phép tính cho hai mũi tên, và kết quả của phép tính ấy không phải là mũi tên.

Ở đâu có hai thứ cùng tác động lên một vật, ở đó người ta cộng mũi tên:

| Vật chuyển động | Mũi tên thứ nhất | Mũi tên thứ hai |
|---|---|---|
| Con thuyền | Mái chèo | Dòng sông |
| Máy bay | Chuyển động của máy bay trong không khí | Gió |
| Con tàu vào cảng | Tàu kéo thứ nhất | Tàu kéo thứ hai |

Vậy 1000 với 1000 là bao nhiêu? Hai mũi tên dài như thế cộng lại có thể được bất cứ độ dài nào từ 0 đến 2000. Góc giữa chúng quyết định.

## Con đường đã đi

![Hình 6. Từ một sợi dây căng đến tổng của hai mũi tên.](figs/06-vi.svg)

Buổi tối, hai người khổng lồ ngồi trên cái bệ trống, chia nhau một chiếc bánh nướng. Alice ngồi giữa, đọc cho họ nghe bài thơ cô vừa viết:

::: {.verse}
**Cách cộng hai mũi tên**

| Đông thì cộng với bên đông,
|     Bắc thì cộng bắc, đừng mong đổi phần.
| Mũi nào đi trước chẳng cần,
|     Đi hai lối khác, dừng chân một nhà.
|
| Nhân hai, gấp bội đường xa,
|     Số âm đứng trước, xoay ra đằng sau.
| Sợi dây còn thiếu ở đâu?
|     Đích đem trừ sợi ban đầu là ra.
|
| Khi chung một hướng, hai nhà
|     Sức đem gộp lại mới là gấp đôi.
| Góc càng mở rộng, sức vơi,
|     Ngược nhau thì tượng đứng chơi, khỏi dời.
:::

Trên đường về, cô ngắm bầu trời chiều và nghĩ đến màu vẽ. Mũi tên nào cũng nhân được với một số, và nhân xong lại cộng được với nhau. Giả sử ta chỉ có ba mũi tên, nhưng muốn nhân, muốn cộng bao nhiêu tùy ý. Ta sẽ đến được những đâu? Giáo sư bảo ông có ba chiếc đèn cất trong hộp, và muốn trả lời câu này thì phải vào chỗ tối.

## Bí mật toán học

> Cho $\mathbf u=(u_1;u_2)$ và $\mathbf v=(v_1;v_2)$ là hai vector trong $\mathbb R^2$, và $c$ là một số thực, gọi là **vô hướng**.
>
> **Tổng:** $\mathbf u+\mathbf v=(u_1+v_1;\ u_2+v_2)$.
>
> **Tích với một số:** $c\mathbf u=(cu_1;\ cu_2)$, và $\|c\mathbf u\|=|c|\,\|\mathbf u\|$.
>
> **Hiệu:** $\mathbf u-\mathbf v=\mathbf u+(-1)\mathbf v=(u_1-v_1;\ u_2-v_2)$.
>
> **Vector 0:** $\mathbf 0=(0;0)$.
>
> Trong $\mathbb R^3$, thành phần thứ ba cũng theo đúng cách tính ấy. Với mọi vector có cùng số thành phần, các quy tắc trong bảng ở trên đều đúng.

Hai vạch đơn trong $|c|$ là giá trị tuyệt đối, tức là độ lớn của con số khi bỏ dấu, nên $|-2|=2$. Hai vạch đôi trong $\|\mathbf u\|$ là độ dài của mũi tên. Công thức có cả hai loại vạch nói rằng $-2\mathbf u$ dài gấp đôi $\mathbf u$, dù chỉ về hướng ngược lại. Nói chung, mỗi thành phần của $c\mathbf u$ gấp $c$ lần, nên mỗi bình phương gấp $c^2$ lần, mà căn của $c^2$ là $|c|$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng | Mũi tên này nối tiếp mũi tên kia, hoặc đường chéo của hình bình hành | Gộp hai lực kéo hay hai chuyển động |
| Độ dài của tổng | Đường thẳng bên cạnh đường gấp khúc | Nhớ rằng gộp hai sức thường không được trọn cả hai |
| Tích với một số | Mũi tên dài ngắn khác nhau trên cùng một đường thẳng | Lấy nhiều hơn, ít hơn hay ngược lại |
| Vector $\mathbf 0$ | Chuyến đi bộ ngày Chủ nhật kết thúc ở cửa nhà | Nói rằng cộng lại không còn gì |
| Hiệu | Mũi tên từ ngọn của a đến ngọn của w | Tìm phần còn thiếu |
| Các quy tắc | Mỗi thành phần là một con số | Tính với mũi tên như tính với số |

## Thử nghĩ xem

1. Boris kéo với lực 1000 niutơn, một em bé kéo với lực 100 niutơn. Lực tổng cộng lớn nhất và nhỏ nhất là bao nhiêu?
2. Ba người khỏe như nhau cùng kéo một chiếc vòng, hai người cạnh nhau cách nhau một góc 120°. Chiếc vòng sẽ thế nào?
3. Tổng của hai mũi tên có thể dài hơn từng mũi tên mà vẫn ngắn hơn hai độ dài cộng lại không? Câu trả lời nằm trong bảng các góc.

::: {.answers}
**Lời giải.** 1. Lớn nhất là 1100 niutơn, khi cả hai kéo cùng hướng. Nhỏ nhất là 900, khi em bé kéo ngược hướng với Boris. Em bé không thể làm cho tổng thành $\mathbf 0$, vì muốn thế thì mũi tên này phải đúng bằng mũi tên kia quay ngược lại. 2. Chiếc vòng đứng yên. Ở góc 120°, hai người kéo bằng một người, và lực ấy ngược hướng hoàn toàn với người thứ ba. 3. Có thể. Ở góc 60° và 90°, tổng dài 1732 và 1414, đều lớn hơn 1000 và nhỏ hơn 2000.
:::

## Ghi chú lịch sử

**Con thuyền trong sách của Newton.** Isaac Newton đặt quy tắc hình bình hành ở gần đầu cuốn *Principia*, làm hệ quả thứ nhất của các định luật chuyển động. Trong đó, theo bản dịch tiếng Anh năm 1729, ông nói thế này. Chỉ chịu một lực, vật đi hết một cạnh của hình bình hành trong một khoảng thời gian. Chịu cả hai lực, cũng trong khoảng thời gian ấy, vật đi hết đường chéo. Lý do ông đưa ra chính là điều ta đã thấy ở bờ sông. Lực thứ hai đẩy vật chạy dọc theo cạnh bên kia chứ không đẩy vật lại gần cạnh ấy. Vì thế thời gian đến nơi không đổi, chỉ có chỗ đến thay đổi. Cũng vì vậy Oliver mất 50 giây khi có dòng sông, và nếu nước đứng yên thì cậu vẫn mất 50 giây.

*Nguồn: I. Newton, The Mathematical Principles of Natural Philosophy, bản dịch năm 1729, Axioms or Laws of Motion, Corollary I.*

**Một cuốn sách tiếng Hà Lan.** Trước Newton một trăm năm, Simon Stevin đã viết về những lực giữ cho nhau cân bằng. Ông viết bằng tiếng Hà Lan chứ không bằng tiếng Latinh, và có nêu rõ lý do vì sao chọn như thế. Cuốn *De Beghinselen der Weeghconst*, nghĩa là "Các nguyên lý của nghệ thuật cân", in năm 1586 và nổi tiếng nhờ tam giác lực. Ta vẽ các lực nối tiếp nhau, gốc của mũi tên sau đặt ở ngọn của mũi tên trước. Nếu ba lực cân bằng thì ba mũi tên khép thành một tam giác, và tổng của chúng là vector $\mathbf 0$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Simon Stevin", MacTutor, Đại học St Andrews.*
