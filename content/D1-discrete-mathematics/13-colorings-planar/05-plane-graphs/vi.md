---
title: Đảo trừ cầu cộng vùng nước
form: 2
quote: "Đã pha: mười hai chén xanh. Đã dùng: mười ba. Con mèo đi ngang qua một chén."
by: "Sổ chi tiêu của bác thợ sơn"
---

Tám giờ sáng, bản đồ mới của thị trấn đến cùng chuyến thuyền chở sữa, cuộn tròn như tấm thảm. Mười hai chén sơn xanh đã xếp trên bàn bếp từ sáu giờ. Hôm qua bác thợ sơn chỉ biết hai con số, hai mươi hòn đảo và ba mươi cây cầu, vậy mà bác tính ra mười hai vùng nước. Giờ thì bốn bàn tay và một con mèo giữ cho tờ giấy phẳng ra, và ai cũng nhìn được.

Mỗi vùng nước một chén. Oliver cầm cây chổi khô chỉ từng chỗ và đếm thành tiếng. Một vùng ở giữa, năm vùng quanh nó, thêm năm vùng phía ngoài nữa. "Mười một," cậu nói. "Thừa một chén rồi."

Bác thợ sơn cầm chén thứ mười hai, đi ra mép giấy, và bắt đầu tô biển khơi.

Vậy mười hai là đúng, và Oliver tự giận mình mất một phút. Nhưng câu đố thì vẫn còn đó. Một thị trấn hai mươi hòn đảo, ba mươi cây cầu có thể vẽ theo nhiều kiểu, mà tấm bản đồ này thì nằm trên thuyền chở sữa suốt đêm. Làm sao biết được nó có mấy vùng nước khi chưa nhìn thấy nó?

![Hình 1. Bản đồ thị trấn, có hai mươi hòn đảo và ba mươi cây cầu. Euclid giữ một góc giấy.](figs/01-vi.svg)

## Hỏi con vịt thì rõ

Hãy nghĩ đến một con vịt không bao giờ chịu bơi qua gầm cầu. Trên bản đồ, đảo chỉ là một chấm, và vịt bơi vòng quanh đảo được nếu không vướng cây cầu nào. Hai chỗ thuộc cùng một **vùng nước** nếu con vịt này bơi được từ chỗ nọ sang chỗ kia. Biển khơi quanh thị trấn cũng là một vùng nước, vì biển có bờ bên kia hay không, vịt cũng mặc. Quên biển là lỗi hay gặp nhất, và lần nào cũng làm ta đếm thiếu đúng một.

Con vịt cần một bản đồ mà không cây cầu nào cắt cây cầu nào. Lá thư đã dặn điều đó. Bản đồ nào vẽ được mà không có chỗ cắt nhau thì gọi là **phẳng**. Bản đang có cứ rối cũng được, miễn là vẽ lại được cho hết rối. Bốn đảo đôi một nối với nhau trông rất rối khi đứng thành hình vuông, vì hai cây cầu dài cắt nhau. Nếu dời một đảo vào giữa ba đảo kia thì vẫn sáu cây cầu ấy chẳng cắt nhau ở đâu cả.

![Hình 2. Bốn đảo đôi một nối với nhau, vẽ theo hai cách. Ở bên phải không cây cầu nào cắt cây cầu nào, và có bốn vùng nước.](figs/02-vi.svg)

## Quy tắc bốn mươi năm

"Bác chưa bao giờ hiểu vì sao," bác thợ sơn nói, "nhưng bốn mươi năm nay lần nào cũng đúng."

Có lần bác đã ghi các con số của những bản đồ mình từng sơn thành từng dòng, trước là số đảo, rồi số cầu, rồi số vùng nước. Lấy số đảo trừ số cầu rồi cộng số vùng nước thì lần nào cũng ra một con số.

| Bản đồ | Đảo | Cầu | Vùng nước | Đảo trừ cầu cộng vùng nước |
|---|---|---|---|---|
| Một đảo đứng riêng | $1$ | $0$ | $1$ | $1-0+1=2$ |
| Hai đảo có một cây cầu | $2$ | $1$ | $1$ | $2-1+1=2$ |
| Một vòng ba đảo | $3$ | $3$ | $2$ | $3-3+2=2$ |
| Bốn đảo đôi một nối với nhau | $4$ | $6$ | $4$ | $4-6+4=2$ |
| Hình vuông nhỏ trong hình vuông lớn, nối các đỉnh | $8$ | $12$ | $6$ | $8-12+6=2$ |

Vậy hôm qua bác đã đi tìm con số thứ ba. Lấy hai mươi đảo trừ ba mươi cây cầu, $20-30=-10$, và từ $-10$ lên đến $2$ thì phải thêm $12$ vùng nước.

Alice thích cái bảng, nhưng cô chưa tin. Biết đâu bản đồ thứ sáu lại ra số khác, và bốn mươi năm cũng chỉ là một danh sách dài. Cô muốn biết cái gì giữ cho con số ấy đứng yên.

## Cơn bão trên bàn bếp

Cô vẽ một thị trấn nhỏ có năm đảo A, C, E, F, K và sáu cây cầu. Bốn cây làm thành hình vuông, từ A sang C, sang E, sang F rồi về A. Một cây nữa bắc chéo từ A sang E, và cây cuối cùng từ E ra K. Thị trấn có ba vùng nước, là hai tam giác và biển.

![Hình 3. Thị trấn nhỏ của Alice và ba vùng nước của nó. Số 3 là biển.](figs/03-vi.svg)

Rồi cô đặt bên cạnh ba tấm thẻ, một ghi số đảo, một ghi số cầu, một ghi số vùng nước, và chơi trò bão. Mỗi lần bão lấy đi một cây cầu, hoặc một hòn đảo cùng cây cầu duy nhất của nó, và phần còn lại phải liền một mảnh.

| Bão lấy đi | Đảo | Cầu | Vùng nước | Kết quả |
|---|---|---|---|---|
| chưa lấy gì | $5$ | $6$ | $3$ | $2$ |
| cây cầu từ A sang E | $5$ | $5$ | $2$ | $2$ |
| cây cầu từ A sang C | $5$ | $4$ | $1$ | $2$ |
| K cùng cây cầu của nó | $4$ | $3$ | $1$ | $2$ |
| C cùng cây cầu của nó | $3$ | $2$ | $1$ | $2$ |
| A cùng cây cầu của nó | $2$ | $1$ | $1$ | $2$ |
| E cùng cây cầu của nó | $1$ | $0$ | $1$ | $2$ |

Mọi con số đều nhỏ dần, còn kết quả ở cột cuối đứng yên. Bão chỉ gây ra hai kiểu thiệt hại, và Alice xem xét từng kiểu.

![Hình 4. Hai kiểu thiệt hại. Ở trên, một cây cầu của vòng bị sập, hai vùng nước nhập làm một. Ở dưới, một đảo cuối đường mất cùng cây cầu của nó, các vùng nước vẫn như cũ.](figs/04-vi.svg)

**Một cây cầu nằm trên vòng.** Với con vịt, vòng là một hàng rào. Vịt ở trong không ra được, vịt ở ngoài không vào được. Vậy vùng nước ở bên này cầu khác với vùng nước ở bên kia. Khi cây cầu sập, hai vùng nhập làm một. Thế là bớt một cây cầu và bớt một vùng nước. Thị trấn vẫn liền một mảnh, vì vẫn đi vòng được theo phần còn lại của vòng.

**Một đảo cuối đường.** Nếu không còn vòng nào thì thị trấn là cây, như ở chương 11. Cây có ít nhất một cây cầu thì có một đảo chỉ còn đúng một cây cầu. Muốn tìm đảo ấy, cứ đi mãi mà không quay đầu lại. Bạn không bao giờ gặp lại một đảo cũ, vì không có vòng. Vậy mỗi bước lại đến một đảo mới, mà số đảo thì có hạn. Sẽ có lúc bạn phải dừng, và chỗ ấy là cuối đường. Vịt bơi vòng qua đầu mút ấy là sang được bên kia cầu. Hai bên cầu là cùng một vùng nước, nên không vùng nước nào mất đi. Thế là bớt một đảo và bớt một cây cầu.

Trong phép tính, đảo và vùng nước được cộng vào, còn cầu bị trừ đi. Vì thế bớt một cây cầu làm kết quả tăng một, còn mất một vùng nước hoặc một đảo làm kết quả giảm một. Cộng lại thì không có gì thay đổi.

Chừng nào còn cầu thì một trong hai kiểu vẫn làm được. Bão cứ thổi cho đến khi chỉ còn một hòn đảo, không cầu, giữa một biển. Ở đó kết quả là $1-0+1=2$. Trên đường đi nó không hề đổi, vậy ngay từ đầu nó đã là $2$. Điều này đúng với mọi bản đồ liền một mảnh, không có chỗ cắt nhau, dù lớn đến đâu:

$$\text{đảo}-\text{cầu}+\text{vùng nước}=2$$

Trong chứng minh này có một điều ta tạm tin, đó là một đường khép kín trên giấy có bên trong và bên ngoài, và không lối nào đi từ trong ra ngoài mà không cắt đường ấy. Nghe thì tưởng chẳng cần chứng minh. Với những đường uốn lượn thật kỳ quặc thì chứng minh rất dài.

::: {.verse}
**Bão và con số hai**

| Bão lấy cầu trên vòng,
| Hai vùng nước thành một.
| Bão lấy đảo cuối đường,
| Cầu cũng theo đi nốt.
|
| Cuối cùng trơ một đảo,
| Không cầu, một biển khơi.
| Đảo cộng với vùng nước,
| Vẫn là hai đó thôi.
:::

## Lá thư phải nói những gì

Giờ thì rõ vì sao lá thư phải dặn kỹ rằng từ đâu cũng đi bộ được đến mọi nơi. Không có câu ấy thì mười hai chỉ là đoán mò. Hai vòng ba đảo ở xa nhau có sáu đảo, sáu cây cầu và ba vùng nước, mà $6-6+3=3$.

![Hình 5. Hai vòng không nối với nhau. Biển mang số 3 và là chung cho cả hai. Có sáu đảo, sáu cây cầu, nên kết quả là $6-6+3$, không phải hai.](figs/05-vi.svg)

Thị trấn gồm nhiều mảnh rời cũng có quy tắc. Hãy bắc một cây cầu từ vòng bên trái sang vòng bên phải. Vịt vẫn bơi vòng qua được, nên vẫn là ba vùng nước như cũ. Nhưng giờ thị trấn liền một mảnh, và $6-7+3=2$. Bỏ cây cầu mới đi thì kết quả tăng thêm một, và đó chính là số $3$ kia. Có ba mảnh thì cần hai cây cầu mới, và kết quả là $2+2=4$. Nói chung, $k$ mảnh cần $k-1$ cây cầu mới, mỗi cây bắc qua một vùng nước chung của hai mảnh, và kết quả là $2+(k-1)=k+1$.

Trong thư còn nói rằng không cây cầu nào cắt cây cầu nào. Ở bên trái Hình 2, con vịt thấy năm vùng nước, và $4-6+5=3$. Ở đó quy tắc không dùng được.

## Hai bên của một cây cầu

Bác thợ sơn còn một cách thứ hai để soát lại bản đồ trước khi mở chén sơn. Bác đi quanh từng vùng nước và đếm những cây cầu gặp trên đường. Cây cầu nào cũng có hai bên, và mỗi bên thuộc về một vùng nước. Vậy cộng hết các số ấy lại thì phải được gấp đôi số cầu. Trên bản đồ này, vùng nước nào cũng có năm cây cầu bao quanh, kể cả biển. Thế là $12\cdot5=60$, và $2\cdot30=60$.

Nếu hai bên cầu là cùng một vùng nước thì ta gặp cây cầu ấy hai lần. Trong thị trấn nhỏ của Alice, mỗi tam giác có ba cây cầu. Đi quanh biển thì ta qua bốn cây cầu phía ngoài, rồi đi dọc cây cầu ra K và đi ngược trở về. Thế là sáu, và $3+3+6=12=2\cdot6$.

![Hình 6. Bên trái là bản đồ lớn, mười hai vùng nước được đánh số, số 12 là biển. Bên phải là đường đi quanh biển của thị trấn nhỏ. Nó đi dọc cây cầu ra K hai lần.](figs/06-vi.svg)

Quy tắc này không chỉ dùng cho thị trấn. Hãy lấy một quả bóng đá khâu từ 12 miếng da năm cạnh và 20 miếng da sáu cạnh. Cắt bỏ một miếng, kéo cái lỗ cho thật rộng rồi trải phần còn lại xuống sàn. Đường khâu giờ là cầu, đỉnh là đảo, còn miếng bị cắt bỏ là biển khơi. Các miếng da có $12\cdot5+20\cdot6=180$ cạnh, mỗi đường khâu hai cạnh, vậy có $90$ đường khâu. Ở mỗi đỉnh có ba miếng gặp nhau, vậy có $180:3=60$ đỉnh. Và $60-90+32=2$.

## Con đường đã đi

![Hình 7. Từ mười hai chén sơn đến quy tắc.](figs/07-vi.svg)

Đến trưa bản đồ đã khô, chỉ trừ một dấu chân mèo màu xanh cạnh bến cảng. Rồi có một việc nhỏ hơn. Trên bãi cỏ sau trường có ba ngôi nhà và ba cái giếng. Nhà nào cũng muốn có lối đi riêng đến từng cái giếng, và không lối nào được cắt lối nào, vì ba nhà ấy không chào hỏi nhau. Tất cả là chín lối đi. Bác thợ sơn cầm một cái que để vạch lối trên cỏ, và bảo sẽ về kịp bữa tối. Bạn thử đoán xem, khi trời tối họ đã vạch được mấy lối?

## Bí mật toán học

> **Đồ thị phẳng:** đồ thị vẽ được trên mặt phẳng sao cho hai cạnh chỉ gặp nhau ở đỉnh chung. Bản vẽ như thế cắt phần còn lại của mặt phẳng thành các **miền**. Có một miền trải ra mãi không có bờ. Đó là **miền ngoài**, và nó cũng được đếm.
>
> **Công thức Euler:** với bản vẽ không có chỗ cắt nhau của một đồ thị liên thông có $v$ đỉnh, $e$ cạnh và $f$ miền,
>
> $$v-e+f=2$$
>
> **Vì sao:** một cạnh trên chu trình có hai miền khác nhau ở hai bên, nên bỏ cạnh ấy thì $e$ và $f$ cùng giảm $1$. Khi không còn chu trình mà $e\ge1$ thì có một đỉnh bậc $1$ (một lá), bỏ đỉnh ấy cùng cạnh của nó thì $v$ và $e$ cùng giảm $1$. Cả hai trường hợp $v-e+f$ đều giữ nguyên, và cuối cùng nó bằng $1-0+1$.
>
> **Hai bên cạnh:** gọi độ dài của một miền là số cạnh trên đường đi quanh miền ấy, cạnh nào có miền này ở cả hai bên thì tính hai lần. Với đồ thị liên thông, độ dài của mọi miền cộng lại bằng $2e$.
>
> **Nhiều mảnh:** với đồ thị có $k$ thành phần liên thông, $v-e+f=1+k$.

Điều ta tạm tin là một đường khép kín chia mặt phẳng thành bên trong và bên ngoài. Đó là định lý Jordan. Công thức còn cho biết $f=2-v+e$. Vậy mọi bản vẽ không có chỗ cắt nhau của cùng một đồ thị liên thông đều có số miền như nhau, dù hình dạng các miền có khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đồ thị phẳng | Một đảo dời vào giữa | Vẽ bản đồ không có chỗ cắt nhau |
| Vùng nước | Con vịt không bơi qua gầm cầu | Đếm các miền, kể cả biển khơi |
| Đảo trừ cầu cộng vùng nước | Mười hai chén sơn trước bữa sáng | Biết hai số thì tìm ra số thứ ba |
| Cơn bão | Con số trên thẻ đứng yên | Chứng minh cho mọi bản đồ một lượt |
| Liền một mảnh | Hai vòng trong một biển | Biết khi nào kết quả không phải là hai |
| Hai bên cầu | Đi một lượt quanh từng vùng nước | Các độ dài cộng lại bằng $2e$ |

## Thử nghĩ xem

1. Một bản đồ liền một mảnh, không có chỗ cắt nhau, có mười đảo và mười lăm cây cầu. Bác thợ sơn cần mấy chén xanh?
2. Oliver bảo cậu đã vẽ một bản đồ liền một mảnh có năm đảo, bốn cây cầu, và đếm được hai vùng nước. Chưa nhìn hình vẽ, bạn nói gì với cậu?
3. Một người thợ khâu bóng muốn làm quả bóng chỉ gồm những miếng da sáu cạnh, và ở mỗi đỉnh có ba miếng gặp nhau. Hãy lấy $f$ miếng rồi đếm số đường khâu và số đỉnh. Quy tắc nói gì?

::: {.answers}
**Lời giải.** 1. $10-15+f=2$, nên $f=7$. Bảy chén, trong đó một chén cho biển. 2. Có một trong ba con số bị sai, hoặc có chỗ cắt nhau, hoặc có thêm một mảnh rời lẫn vào, vì $5-4+2=3$. Năm đảo, bốn cây cầu, liền một mảnh thì có đúng một vùng nước là biển. Bản đồ ấy là cây. 3. Các miếng da có $6f$ cạnh, nên có $3f$ đường khâu và $2f$ đỉnh. Khi ấy $2f-3f+f=0$, mà đáng lẽ phải là $2$. Vậy không có quả bóng nào như thế, dù dùng bao nhiêu miếng.
:::

## Ghi chú lịch sử

**Một công thức trong thư.** Năm 1750 Leonhard Euler viết thư cho người bạn Christian Goldbach, một phần là về chuyện Goldbach cãi nhau với một người bán sách. Trong chính lá thư ấy có công thức về các khối: số đỉnh trừ số cạnh cộng số mặt bằng hai. Euler in nó năm 1752 trong hai bài báo. Ở bài đầu ông thừa nhận mình chưa chứng minh được, còn ở bài sau ông cắt các khối thành những khối tứ diện. Chứng minh ấy còn chỗ hổng, vì ông chỉ nghĩ đến những khối không bị lõm. Năm 1813 Antoine-Jean Lhuilier nhận ra rằng con số ấy thay đổi khi khối có lỗ thủng. Có một lỗ thì nó bằng không, và thêm mỗi lỗ nữa thì nó giảm hai.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of Topology", MacTutor.*

**Alice và những khối của một không gian khác.** Alicia Boole sinh năm 1860 ở Cork, và bạn bè gọi bà là Alice. Bà chưa từng học đại học. Năm mười tám tuổi, bà được người anh rể cho một bộ khối lập phương nhỏ bằng gỗ, và nhờ chúng bà tập nghĩ trong không gian bốn chiều. Ở đó có sáu khối đều, và bà tìm ra cả sáu. Bà dựng mô hình bằng bìa cho các lát cắt của chúng, như ta có thể cho xem một quả táo qua từng lát. Lấy chồng rồi, tiền thì ít mà việc thì nhiều. Năm 1895 bà gửi ảnh chụp các mô hình cho Pieter Schoute ở Hà Lan, và ông muốn gặp bà ngay. Hai người làm việc cùng nhau gần hai mươi năm, và năm 1914 Đại học Groningen trao cho bà bằng tiến sĩ danh dự.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Alicia Boole Stott", MacTutor.*
